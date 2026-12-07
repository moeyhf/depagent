[Feature]: Expose Generic Autofill Support via CDP (Autofill.trigger)
### Feature description

Chrome DevTools Protocol (CDP) exposes the Autofill.trigger method, which allows triggering browser autofill programmatically using a single anchor field.

However, Puppeteer currently provides only limited support around autofill (mainly focused on credit card scenarios), and there is no clear high-level API that exposes the full capabilities of Autofill.trigger.
