# New phone, MFA not working

## Symptoms

The user replaced a phone and cannot approve sign-ins.

## Steps

1. Verify identity in a way that does not rely on the caller, such as a callback to the number on file or a check with their manager. **Attackers make this exact request.**
2. In the Entra admin center, open the user, then Authentication methods.
3. Remove the old phone's method.
4. Issue a Temporary Access Pass, if your organization allows it, and give it only to the verified user.
5. Have the user register the new phone at aka.ms/mysecurityinfo.
6. If the old phone was lost or stolen, also revoke sessions.

## Confirm the fix

The user signs out, signs in again and approves on the new phone.

## Escalate when

Escalate to security if identity cannot be verified, or if the user reports prompts they did not start. Do not reset anything first.
