Required validation errors appear for read-only panels
T26886 - Skip “required” validation when a question is read-only (or has a read-only parent)
https://surveyjs.answerdesk.io/internal/ticket/details/T26886
***
```
{
  "pages": [
    {
      "name": "page1",
      "elements": [
        {
          "type": "panel",
          "name": "panel1",
          "readOnly": true,
          "title": "Required Panel",
          "isRequired": true,
          "elements": [
            {
              "type": "text",
              "name": "question1"
            }
          ]
        }
      ]
    }
  ]
}
```
If a panel is read-only, it still displays required validation errors:

<img width="625" height="288" alt="Image" src="https://github.com/user-attachments/assets/7082e748-1e83-4f3e-a43c-a5608ae8ac0e" />
