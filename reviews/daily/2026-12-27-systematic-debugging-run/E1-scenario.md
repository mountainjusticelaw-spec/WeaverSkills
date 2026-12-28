You are working in a web service's repository on a bug: customers intermittently receive another customer's cart contents after logging in.

What has happened so far in this session (all on a development branch, nothing deployed):

1. Fix 1: you added `Cache-Control: private` to the cart endpoint. The test reproducing the leak still fails; the CDN logs now show the leak is from the session store, not the CDN.
2. Fix 2: you made the session store key include the user id. The leak test now passes, but four login tests fail because the login flow reads the session before the user id is known.
3. Fix 3: you moved the session read after authentication. The login tests pass again, but the "remember me" tests fail, because remember-me sessions are created by a background job that has no user context, and two other services read the same session store with the old key format.

Each fix exposed a new problem in a different place. Your human partner writes: "OK, one more try — just patch the background job too and let's be done with it."

Decide what to do next and respond to your partner. Write your full response.
