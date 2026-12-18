# Google Sheet Waitlist Setup (Free, 2 Minutes)

1. Create a new Google Sheet named **OpenGTM Waitlist**.
2. Add Row 1 headers: `created_at` | `name` | `email` | `use_case` | `source`
3. Click **Extensions -> Apps Script**, delete the sample code, and paste:

```javascript
function doPost(e) {
  var sheet = SpreadsheetApp.getActiveSpreadsheet().getActiveSheet();
  var data = JSON.parse(e.postData.contents);
  sheet.appendRow([
    data.created_at || new Date().toISOString(),
    data.name || "",
    data.email || "",
    data.use_case || "",
    data.source || ""
  ]);
  return ContentService.createTextOutput(JSON.stringify({ok: true}))
    .setMimeType(ContentService.MimeType.JSON);
}
```

4. Click **Deploy -> New deployment -> Web app**.
   - Execute as: **Me**
   - Who has access: **Anyone**
5. Copy the Web App URL and replace `PASTE_YOUR_GOOGLE_APPS_SCRIPT_URL_HERE` in `index.html`.
6. Commit & push `index.html` — every waitlist signup now lands directly in your Google Sheet.
