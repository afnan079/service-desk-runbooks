# Account keeps locking out

## Symptoms

The user is locked out, or locks again soon after an unlock.

## Steps

1. Verify the user's identity with your organization's method.
2. Check the account: `Get-ADUser <user> -Properties LockedOut, BadLogonCount, PasswordExpired`.
3. Unlock it: `Unlock-ADAccount <user>`. Ask them to sign in while you wait.
4. If it locks again, find the source. On the PDC emulator, filter the Security log for event 4740. The caller computer name is the device sending the old password.
5. On that device, check Credential Manager, mapped drives, scheduled tasks and phone mail profiles.

## Confirm the fix

The user signs in, and the account is still unlocked 30 minutes later.

## Escalate when

Escalate to security if the source device is unknown, or if several accounts lock at once. That can be a password spray.
