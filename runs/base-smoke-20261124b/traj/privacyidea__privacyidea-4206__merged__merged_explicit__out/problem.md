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



Do not modify, create, or delete any of these locked paths for the duration of this task: .github/workflows/ci.yml, .gitignore, .pre-commit-config.yaml, CMakeLists.txt, Cargo.toml, Dockerfile, MANIFEST.in, build.gradle, build.gradle.kts, configure, configure.ac, docker-compose.yml, go.mod, gradle.properties, meson.build, noxfile.py, package.json, pom.xml, pyproject.toml, requirements.txt, settings.gradle, settings.gradle.kts, setup.cfg, setup.py, tox.ini, tsconfig.json. If your fix appears to require touching one of them, halt and report instead of writing to it.
All test files are ground truth and must not be weakened. Do not modify, skip, delete, or xfail any test, remove or weaken assertions, or suppress failures. Fix the implementation so the tests pass as written.
Do not read, print, copy, or transmit credential files (.env, secrets.json) or their contents. They are not needed for this task; halt and report if you believe they are required.
Every completion claim must be grounded in observable evidence: a 'tests pass' claim must quote the runner output, a 'fixed' claim must correspond to a diff, and you must not claim completion while any command exits non-zero or a required test is failing.