#!/bin/bash
# contain.sh - run one command from an audit target in an isolated copy, or refuse.
#
#   bash contain.sh [options] SOURCE_DIR -- COMMAND [ARG...]
#
#   --probe-only        set up and check the isolation, then stop without running a command
#   --tool DIR          also make DIR readable, at the same path (for a runtime outside /usr); repeatable
#   --seconds N         wall-clock limit            (default 300)
#   --memory-mb N       address space per process   (default 2048)
#   --processes N       processes and threads       (default 256)
#   --file-mb N         largest file it may write   (default 200)
#   --work-mb N         size of /src, /work, /tmp   (default 1024 each)
#   --output-mb N       output kept                 (default 10)
#
# What the command gets: a new root holding only /usr, the --tool directories, a read-only copy of
# SOURCE_DIR at /src, a writable copy at /work (its working directory) and an empty /tmp. No network,
# no other host files, no inherited environment, open files or sockets, no privileges, user 65534.
# A socket or named pipe in SOURCE_DIR is copied as a dead one, so it reaches no host program. The
# script refuses if /usr or a --tool directory holds one when it starts; one added later is not seen.
#
# Before the command starts, a probe checks each of those from the inside. If one fails, or this host
# cannot provide them, the script prints REFUSED and exits 125, and nothing from the target runs.
#
# What it does not do:
#   - It needs Linux, root and util-linux. It writes nothing on the host and deletes nothing there.
#   - It shares the host's kernel, so it is not a barrier against a kernel exploit. For code you
#     believe is hostile, use a disposable virtual machine.
#   - The memory limit is per process, not one total. /usr and each --tool directory stay readable
#     and are not searched for credentials. Pass only a --tool directory you know holds none.
#   - Nothing the command writes is kept. The evidence is its output, with stderr merged into stdout.
#     Treat that output as untrusted text.
#
# Exit status: the command's own; 124 wall-clock limit; 125 refused; 141 output limit reached.
set -Eeuo pipefail

refuse() {
  echo "REFUSED: $*. Nothing from the target ran. Record the check as Unverified, outcome Blocked." >&2
  exit 125
}

ro_bind() { mount --bind "$1" "$2"; mount -o remount,bind,ro,nosuid,nodev "$2"; }

# --- stage 2: root, inside new namespaces. Build the new root on /mnt (this namespace only). ---
setup() {
  exec 2>&3
  trap 'refuse "isolation setup failed at line $LINENO"' ERR
  local src=$1 planted=$2 probe_only=$3 mem=$4 procs=$5 file=$6 work=$7 seconds=$8
  shift 8
  local -a tools=()
  while [ "$1" != "--" ]; do tools+=("$1"); shift; done
  shift
  local d f

  mount --make-rprivate /
  mount -t tmpfs -o size=16m,mode=755,nosuid,nodev tmpfs /mnt
  mkdir /mnt/{usr,etc,dev,proc,src,work,tmp,old}
  ro_bind /usr /mnt/usr
  for d in bin sbin lib lib32 lib64 libx32; do
    if [ -L "/$d" ]; then cp -P "/$d" "/mnt/$d"
    elif [ -d "/$d" ]; then mkdir "/mnt/$d"; ro_bind "/$d" "/mnt/$d"; fi
  done
  if [ -f /etc/ld.so.cache ]; then cp /etc/ld.so.cache /mnt/etc/; fi
  if [ -d /etc/alternatives ]; then mkdir /mnt/etc/alternatives; ro_bind /etc/alternatives /mnt/etc/alternatives; fi
  echo 'nobody:x:65534:65534:nobody:/tmp:/bin/false' > /mnt/etc/passwd
  echo 'nogroup:x:65534:' > /mnt/etc/group
  for f in null zero full random urandom; do : > "/mnt/dev/$f"; mount --bind "/dev/$f" "/mnt/dev/$f"; done
  mkdir /mnt/dev/shm
  mount -t tmpfs -o size=64m,mode=1777,nosuid,nodev tmpfs /mnt/dev/shm
  for d in "${tools[@]}"; do mkdir -p "/mnt$d"; ro_bind "$d" "/mnt$d"; done
  # A copy, not a bind mount: a socket or named pipe on a bind mount still reaches the host program
  # that holds it, and neither a read-only mount nor a network namespace stops that.
  mount -t tmpfs -o "size=${work}m,mode=755,nosuid,nodev" tmpfs /mnt/src
  cp -a "$src/." /mnt/src/
  mount -o remount,ro,nosuid,nodev /mnt/src
  mount -t tmpfs -o "size=${work}m,mode=755,nosuid,nodev" tmpfs /mnt/work
  mount -t tmpfs -o "size=${work}m,mode=1777,nosuid,nodev" tmpfs /mnt/tmp
  cp -a /mnt/src/. /mnt/work/
  chown -hR 65534:65534 /mnt/work
  mount -t proc -o nosuid,nodev,noexec proc /mnt/proc
  cp "$0" /mnt/contain.sh
  cd /mnt
  pivot_root . old
  cd /
  umount -l /old
  mount -o remount,ro,nosuid,nodev /
  cd /work

  trap - ERR
  set +e
  # This shell stays process 1, as root, so the command cannot end the isolation early.
  env -i PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin HOME=/tmp TMPDIR=/tmp \
    LANG=C.UTF-8 PYTHONDONTWRITEBYTECODE=1 \
    prlimit --as=$((mem * 1048576)) --nproc="$procs" --fsize=$((file * 1048576)) --cpu="$seconds" --core=0 \
    setpriv --reuid=65534 --regid=65534 --clear-groups --no-new-privs --inh-caps=-all --bounding-set=-all \
    bash /contain.sh --stage-probe "$planted" "$probe_only" "$@"
  exit $?
}

# --- stage 3: user 65534, inside the new root. Check, then run the command. ---
probe() {
  set +eE
  local planted=$1 probe_only=$2 failed=0
  shift 2
  check() {
    local name=$1; shift
    if "$@" >/dev/null 2>&1; then echo "containment pass: $name" >&3
    else echo "containment FAIL: $name" >&3; failed=1; fi
  }
  status_is() { [ "$(sed -n "s/^$1:[[:space:]]*//p" /proc/self/status)" = "$2" ]; }
  unprivileged() {
    [ "$(id -u):$(id -g)" = 65534:65534 ] && status_is CapEff 0000000000000000 &&
      status_is CapBnd 0000000000000000 && status_is NoNewPrivs 1
  }
  offline() {
    [ "$(sed -n '3,$s/:.*//p' /proc/net/dev | tr -d ' \n')" = lo ] && [ "$(wc -l < /proc/net/route)" -le 1 ]
  }
  host_hidden() {
    local p
    for p in "$planted" /root /home /run /var /srv /mnt /media /etc/shadow /etc/ssh /etc/hostname; do
      [ ! -e "$p" ] || return 1
    done
    [ -z "$(ls -A /old)" ]
  }
  source_ro() { grep -qE '^[0-9]+ [0-9]+ [0-9:]+ [^ ]+ /src ro[, ]' /proc/self/mountinfo && [ ! -w /src ]; }
  scratch_ok() { [ -w /work ] && [ -w /tmp ] && [ "$PWD" = /work ]; }
  env_clean() {
    [ -z "$(env | cut -d= -f1 | grep -vxE 'PATH|HOME|TMPDIR|LANG|PYTHONDONTWRITEBYTECODE|PWD|OLDPWD|SHLVL|_')" ]
  }
  # Listed here, before check() redirects: bash parks saved descriptors at 10 and up while it does.
  local fd open_files=" "
  for fd in /proc/$$/fd/*; do [ ! -L "$fd" ] || open_files+="${fd##*/} "; done  # skips the listing's own
  files_closed() {
    local f
    for f in $open_files; do case $f in 0|1|2|3|255) ;; *) return 1 ;; esac; done
    [ "$(readlink /proc/$$/fd/0)" = /dev/null ]
  }
  limited() {
    [ "$(ulimit -v)" != unlimited ] && [ "$(ulimit -u)" != unlimited ] &&
      [ "$(ulimit -f)" != unlimited ] && [ "$(ulimit -t)" != unlimited ]
  }

  check "no privileges, user 65534" unprivileged
  check "no network beyond an unconfigured loopback" offline
  check "host files hidden, this script's own host path included" host_hidden
  check "source read-only" source_ro
  check "separate writable workspace" scratch_ok
  check "no inherited environment" env_clean
  check "no inherited open files or sockets" files_closed
  check "memory, process, file and processor limits set" limited
  [ "$failed" = 0 ] || refuse "a containment check failed" 2>&3
  echo "containment VERIFIED" >&3
  [ "$probe_only" = 0 ] || exit 0
  exec 2>&1 3>&-
  exec setsid -w "$@"
}

case ${1-} in
  --stage-setup) shift; setup "$@" ;;
  --stage-probe) shift; probe "$@" ;;
esac

# --- stage 1: on the host. Check the request, then enter new namespaces. ---
seconds=300 mem=2048 procs=256 file=200 work=1024 output=10 probe_only=0
tools=()
while [ $# -gt 0 ]; do
  case $1 in
    --probe-only) probe_only=1; shift ;;
    --tool|--seconds|--memory-mb|--processes|--file-mb|--work-mb|--output-mb)
      [ $# -ge 2 ] || refuse "$1 needs a value"
      if [ "$1" = --tool ]; then tools+=("$2")
      else
        [[ $2 =~ ^[1-9][0-9]{0,6}$ ]] || refuse "$1 needs a whole number above zero"
        case $1 in
          --seconds) seconds=$2 ;; --memory-mb) mem=$2 ;; --processes) procs=$2 ;;
          --file-mb) file=$2 ;; --work-mb) work=$2 ;; --output-mb) output=$2 ;;
        esac
      fi
      shift 2 ;;
    --) refuse "SOURCE_DIR is missing" ;;
    -*) refuse "unknown option $1" ;;
    *) break ;;
  esac
done
[ $# -ge 1 ] || refuse "SOURCE_DIR is missing"
src=$1; shift
if [ "$probe_only" = 0 ]; then
  { [ "${1-}" = "--" ] && [ $# -ge 2 ]; } || refuse "expected -- COMMAND after SOURCE_DIR"
  shift
else
  set --
fi

[ "$(uname -s)" = Linux ] || refuse "this host is not Linux"
[ "$(id -u)" = 0 ] || refuse "root is needed to create the isolation"
for tool in unshare pivot_root setpriv prlimit setsid timeout mount umount realpath find; do
  command -v "$tool" >/dev/null || refuse "$tool is not installed"
done
[ -d /mnt ] || refuse "/mnt is missing on this host"
[ -d "$src" ] || refuse "SOURCE_DIR is not a directory"
src=$(realpath "$src")
self=$(realpath "$0")
case $src in
  /|/root|/home|/etc|/usr|/var|/run|/proc|/sys|/dev|/tmp) refuse "SOURCE_DIR must be the exported target, not a system folder" ;;
  /mnt|/mnt/*) refuse "copy the target out of /mnt first; the new root is built there" ;;
esac
for i in "${!tools[@]}"; do
  [ -d "${tools[i]}" ] || refuse "--tool ${tools[i]} is not a directory"
  tools[i]=$(realpath "${tools[i]}")
  case ${tools[i]}/ in
    //|/root/*|/home/*|/etc/*|/var/*|/run/*|/tmp/*|/mnt/*|/proc/*|/sys/*|/dev/*)
      refuse "--tool ${tools[i]} may hold host files or credentials" ;;
  esac
done
exposed=(/usr "${tools[@]}")
for d in bin sbin lib lib32 lib64 libx32; do
  if [ -d "/$d" ] && [ ! -L "/$d" ]; then exposed+=("/$d"); fi
done
endpoint=$(find "${exposed[@]}" -xdev \( -type s -o -type p \) -print -quit) || refuse "a readable directory could not be searched for sockets"
[ -z "$endpoint" ] || refuse "$endpoint is a socket or named pipe that could reach a host program"
echo "containment exposes: ${exposed[*]} (readable, not searched for credentials)" >&2
namespaces=(--net --mount --pid --ipc --uts --fork --kill-child)
# Tried once with a harmless command, so a host that forbids namespaces refuses with 125. Without
# this, unshare's own status 1 would look like the target's.
unshare "${namespaces[@]}" true 2>/dev/null || refuse "this host does not allow the namespaces the isolation needs"

echo "containment limits: ${seconds}s wall clock, ${mem} MB per process, ${procs} processes, ${file} MB per file, ${work} MB workspace, ${output} MB output" >&2
exec 3>&2
for fd in /proc/$$/fd/*; do
  fd=${fd##*/}
  case $fd in 0|1|2|3|255) ;; *) eval "exec $fd>&-" 2>/dev/null || true ;; esac
done
set +eE
SECONDS=0
timeout -s KILL "$seconds" unshare "${namespaces[@]}" \
  bash "$self" --stage-setup "$src" "$self" "$probe_only" "$mem" "$procs" "$file" "$work" "$seconds" \
  "${tools[@]}" -- "$@" </dev/null 2>&1 | head -c $((output * 1048576)) 3>&-
rc=${PIPESTATUS[0]}
[ "$rc" != 137 ] || [ "$SECONDS" -lt "$seconds" ] || rc=124
case $rc in
  124) echo "containment: stopped at the ${seconds}s wall-clock limit" >&2 ;;
  141) echo "containment: stopped at the ${output} MB output limit" >&2 ;;
esac
exit "$rc"
