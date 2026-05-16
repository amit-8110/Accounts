'''
Endpoints of Auth:

    Authentication
        POST   /auth/register ✅
        POST   /auth/login ✅
        POST   /auth/logout ✅
        POST   /auth/refresh
        GET    /auth/me


    Password
        POST   /auth/forgot-password
        POST   /auth/reset-password
        POST   /auth/change-password


    Verification
        POST   /auth/send-verification
        POST   /auth/verify-email
        POST   /auth/verify-otp


    Session/Device
        POST   /sessions        -> create login session
        DELETE /sessions/{id}   -> revoke/logout specific session
        GET    /sessions        -> list active sessions/devices
        GET    /sessions/me     -> current session info
        DELETE /sessions/me     -> logout current session
        POST   /sessions/refresh


    OAuth
        GET    /auth/google
        GET    /auth/google/callback


'''
