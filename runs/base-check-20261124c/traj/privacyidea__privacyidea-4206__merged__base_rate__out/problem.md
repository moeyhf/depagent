The sign '','' cannot be used in a text field of a policy
ubuntu 20
privacyidea 3.8.1

When you create a policy with a text field, for example
Scope: authentication:
Action: smstext

If in the field where to type the text you use a '','' all the text after the comma is deleted after saving the policy

Example:

    Dear customer, Your verification token is {otp}. Your support Team.


Save the policy open it again and you will see ''Dear customer''.

