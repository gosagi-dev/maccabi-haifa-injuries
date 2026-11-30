# היסטורית פציעות מכבי חיפה

אתר סטטי שמציג לכל שחקן בסגל של מכבי חיפה בובה, את היסטוריית הפציעות שלו, מקום הפציעה על הבובה, צפי חזרה ומי אמר אותו.

A static page: one bobblehead per Maccabi Haifa player, with injury history, injury location, expected return and the source of each estimate (club, @digitupbro, press, Transfermarkt).

## קבצים
- `index.html` – האתר (נבנה מ־`template.html` ו־`players.json`). אפשר להפעיל ב־GitHub Pages.
- `players.json` – הנתונים: פציעות לפי שחקן.
- `template.html`, `build.py` – בניית הדף: `python3 build.py`.
- `doll-<מספר>.jpg` – תמונות הבובות.

## מקורות נתונים
Transfermarkt (תאריכי פציעה וחזרה), האתר הרשמי של מכבי חיפה (הודעות רפואיות), חשבון X של אורי (@digitupbro), ודיווחי עיתונות. לא נמצא תמיד צפי רשמי. פציעות קלות עלולות לחסור.

## הערות
- הבובות נוצרו עם AI מתוך תמונות הסגל באתר המועדון. הפרויקט אינו קשור למועדון.
- הנתונים נכון ל־29.11.2026 ואינם ייעוץ רפואי.
