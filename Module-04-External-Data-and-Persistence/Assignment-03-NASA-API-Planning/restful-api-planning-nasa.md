# RESTful API Planning: NASA Space Explorer Dashboard

## 1. API Selection
The proposed client will use NASA's Astronomy Picture of the Day (APOD) API, which publishes astronomy media and explanatory metadata. This public API is suitable for practicing asynchronous requests, JSON processing, dynamic rendering, and error handling. NASA's current APOD resource is `https://science.nasa.gov/wp-json/wp/v2/apod-basic` (the older `/planetary/apod` endpoint is scheduled for retirement on December 1, 2026). A dated APOD is identified through the `date=YYYY-MM-DD` query parameter. The design uses stateless requests: each GET supplies the information needed to identify the resource, without relying on server-side session state. NASA provides read-only resources; saving favorites is a separate, proposed local backend responsibility.

## 2. Endpoint Mapping and REST Principles
| Method | Endpoint | Purpose and contract |
|---|---|---|
| GET | `https://science.nasa.gov/wp-json/wp/v2/apod-basic?date=2026-09-11` | Fetch one dated APOD record, including date, title, explanation, media type, and media/page URLs. |
| GET | `https://science.nasa.gov/wp-json/wp/v2/apod-basic?start_date=2026-09-01&end_date=2026-09-07` | Fetch a date range for a dynamic list of records. |
| GET | `/api/favorites` (proposed Python backend) | Return locally saved favorites as a JSON array. |
| POST | `/api/favorites` (proposed Python backend) | Accept validated JSON describing a favorite APOD; return HTTP 201 and a saved record. |
| DELETE | `/api/favorites/{id}` (optional proposed backend) | Remove a saved favorite by its resource identifier; return HTTP 204. |

These resource-oriented URLs use nouns to identify APOD records or favorites and standard HTTP verbs to distinguish retrieval, creation, and deletion. Each request is independent and communicates via JSON; the proposed backend will not require a browser session to interpret a submission. NASA's public APOD service is **not** expected to accept POST requests.

## 3. Data Flow Diagram (Textual)

`User opens dashboard → browser shows “Loading…” → JavaScript fetch() sends HTTPS GET with Accept: application/json → check response.ok → parse response.json() → normalize one record or array → render accessible cards/table → apply media-type styling → clear loading indicator`

The browser uses `async/await` and `fetch()` with an `Accept: application/json` header. A selected date or date range becomes an encoded query string. The client checks the HTTP status before parsing JSON and handles network errors, invalid dates, unexpected response shapes, missing media fields, and rate-limit responses. A visible error message and Retry button replace the loading indicator when requests fail. Empty responses show “No astronomy entries found.” No API key is embedded in committed code; if a key is required for expanded usage, a server-side proxy will protect it. The initial plan uses public/demo access within documented limits.

For one result, display the title, date, explanation, credit (when available), and media. For a range, map the JSON records into a table or card collection. Render images with meaningful alternative text; for videos, display a video link or safe supported embed rather than assuming the URL is an image. Apply CSS classes such as `.media-image` and `.media-video` based on `media_type`; add `.has-credit` when attribution is provided. Treat external content as untrusted and insert descriptive text using `textContent`, not raw HTML.

## 4. Form Handling and JSON Submission Contract
The “Save Favorite” form will contain:

| Field | Control | Local validation |
|---|---|---|
| APOD date | Date input | Required; valid ISO date; between 1995-06-16 and today's date. |
| Title | Text input | Required; trim whitespace; 1–150 characters. |
| Media URL | URL input | Required; valid HTTPS URL. |
| Media type | Select (`image` / `video`) | Required; must match one of the allowed values. |
| Personal note | Textarea | Optional; maximum 300 characters. |

On submission, JavaScript prevents the default browser action, validates fields, displays inline error messages, and creates a JSON object. The proposed POST contract is:

```http
POST /api/favorites
Content-Type: application/json
Accept: application/json
```

```json
{
  "date": "2026-09-11",
  "title": "M83: The Southern Pinwheel",
  "media_url": "https://example.org/nasa-media.jpg",
  "media_type": "image",
  "note": "Interesting spiral galaxy."
}
```

The example media URL is illustrative, not a real NASA asset. The planned Python backend will independently revalidate the fields, assign an identifier, persist the favorite, and return `201 Created` with JSON. Invalid input returns `400 Bad Request` with field-level errors; duplicate favorites may return `409 Conflict`. The browser displays success or failure feedback and updates the favorites list after a successful response. This backend is a documented contract only; building it is outside this assignment's scope.

## 5. Technology Stack and Testing
- **Frontend:** HTML5, CSS3, vanilla JavaScript, browser Fetch API, and accessible form controls.
- **Proposed backend:** Python and Flask for the future favorites REST endpoints (not implemented for this deliverable).
- **Development:** VS Code or Spyder for editing; Git and GitHub for version control; browser developer tools for inspecting requests and responsive layout.
- **Testing:** Manual browser checks, network throttling/offline simulation, invalid-date and empty-state checks, and Postman or curl for endpoint inspection. Optional JavaScript unit tests can validate form rules and response normalization.
- **Deployment plan:** Publish static frontend files using GitHub Pages or another static host after implementation. Deploy the optional Flask service separately, configure its public base URL and CORS policy, use HTTPS, and keep credentials in environment variables. This assignment submits the plan only, not a deployed application.

## 6. Chronological Implementation Steps
1. Create the `restful-api-planning` GitHub repository, add this Markdown plan, and confirm the NASA endpoint documentation.
2. Scaffold `index.html`, `styles.css`, and `app.js` for a future implementation.
3. Implement asynchronous GET requests with `fetch()`, loading indicators, response-status checks, and retryable error messages.
4. Parse and normalize JSON, then render a single APOD and date-range results as cards or a table.
5. Add date selection and a Save Favorite form with required-field, format, length, and date-range validation.
6. Define and later integrate JSON POST to the planned Flask favorites endpoint; display submission feedback.
7. Apply conditional CSS for image versus video entries, missing credit, validation errors, and responsive layouts.
8. Test normal, empty, invalid, offline, and rate-limited scenarios; review accessibility and API usage limits.
9. Document setup, endpoint contracts, test cases, and deployment steps; perform a final GitHub review.

## 7. Review and Submission
The planning deliverable is this file, `restful-api-planning.md`, committed to a **new public GitHub repository**. The repository URL will be included in the course submission once the repository is created. No backend or live deployment is required at this stage.

## References
NASA. (n.d.). *NASA Open APIs: APOD*. https://api.nasa.gov/

Public APIs. (n.d.). *Public APIs* [GitHub repository]. https://github.com/public-apis/public-apis
