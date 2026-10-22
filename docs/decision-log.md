# ClearTerms Decision Log

## D001 Application stack

**Decision:** Use React with Vite, Python with FastAPI, and MongoDB.

**Reason:** React supports the interactive evidence-linked interface. Python has mature PDF, DOCX, language-processing, and AI libraries. MongoDB can store the nested temporary analysis structure and supports automatic expiry through TTL indexes.

## D002 No accounts in the minimum viable product

**Decision:** The first release will not include registration, login, or saved history.

**Reason:** Authentication and permanent sensitive-document storage would add security work without improving the core research contribution. The architecture can add accounts later if the core system is complete and tested.

## D003 Same-language explanations

**Decision:** English, French, and Arabic agreements will receive explanations in their detected primary language.

**Reason:** This satisfies the supervisor's multilingual requirement while avoiding translation as a separate source of misunderstanding.

## D004 Machine-readable documents only

**Decision:** The first release supports machine-readable PDF, DOCX, and pasted text. Scanned-document OCR is excluded.

**Reason:** OCR quality in three languages would create a separate research and testing problem and could prevent completion of the core evidence-linked analysis.

## D005 AI provider isolation

**Decision:** AI calls will be made through a backend provider interface with structured output validation.

**Reason:** Provider isolation protects secrets, allows mock testing, and makes it possible to change models without rewriting the interface or document pipeline.

