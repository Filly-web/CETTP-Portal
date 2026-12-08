# V3.12.35 – Digital Invoice Completion Email and CETTP Download

## Changes
- When Tax Compliance completes a digital tax invoice, the final generated Word invoice is attached to the initiator confirmation email through CETTP's existing central Gmail SMTP service.
- The completion email now clearly explains that the final invoice is also available in CETTP, with instructions to open Initiator Portal → My EFD Requests → Download.
- The email includes the request reference, customer, TRA verification code, receipt time, final filename and a direct link to the My EFD Requests page.
- The retry-email workflow sends the same attachment and portal download instructions.
- The initiator's invoice detail page labels the download as the final processed invoice and confirms continued portal availability.
- Existing authenticated download route continues to restrict initiators to their own requests; Tax Compliance and Administrators retain their existing access.

## Data and deployment
- No database migration or schema change.
- Existing central Gmail SMTP settings and recipient (`requester_email`) are retained.
- Existing invoice files, requests, users, permissions and unrelated modules are preserved.
