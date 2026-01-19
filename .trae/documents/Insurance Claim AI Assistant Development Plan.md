# Insurance Claim AI Assistant Development Plan

Based on your requirements and the provided UI design, I propose the following implementation plan to build the "Insurance Claim Assistant" WeChat Mini Program.

## 1. Technical Architecture
*   **Frontend**: UniApp (Vue 3) - Compiles to WeChat Mini Program.
*   **Backend**: Python FastAPI - Strong support for AI/LLM integration.
*   **AI Engine**: Minimax (via API).
*   **Database**:
    *   **Relational**: SQLite (for MVP) or PostgreSQL (for user/contract metadata).
    *   **Vector**: ChromaDB (Local) for retrieving contract content (RAG).
*   **Storage**: Local filesystem with strict `{user_id}` directory isolation.

## 2. Implementation Steps

### Phase 1: Project Initialization & Structure
1.  Create project root `itech/`.
2.  Initialize **Backend** (`itech/backend`) with FastAPI scaffolding.
3.  Initialize **Frontend** (`itech/frontend`) with UniApp (Vue3) template.

### Phase 2: Backend Core & Data Management
1.  **User & Auth**: Implement simple user identification (mock WeChat Login for dev) to ensure data isolation.
2.  **Contract Module**:
    *   **File Upload API**: Support PDF/Image uploads.
    *   **Storage Logic**: Save files to `storage/{user_id}/` to guarantee no cross-access.
    *   **Processing**: Implement text extraction (OCR/PDF parsing) from contracts.
    *   **Vectorization**: Embed contract text into ChromaDB for AI retrieval.
3.  **Chat Module**:
    *   **Session Management**: Store chat history.
    *   **Intent Recognition**: Determine if user is asking about claims vs. general chat.

### Phase 3: AI Logic Implementation (The "Brain")
1.  **Minimax Integration**: Setup API client.
2.  **RAG Pipeline**:
    *   Retrieve relevant contract clauses based on user description.
3.  **Prompt Engineering (Critical)**:
    *   **Eligibility Check**: Analyze extracted clauses vs. user description.
    *   **Medical Info Extraction**: Force extraction of Time, Hospital, Payment Amount.
    *   **Multi-Contract Logic**: Rules for handling multiple policies and mutual exclusion (picking the highest payout).

### Phase 4: Frontend UI Development (Based on Design)
1.  **Home Page**: Chat interface with "AI Claims Assistant" branding.
2.  **Sidebar**: "My Contracts" list and navigation.
3.  **Contract Management**:
    *   "My Contracts" List View.
    *   "Add Contract" Flow (Upload -> Confirm).
4.  **Chat Interface**:
    *   Message bubbles.
    *   Structured cards for Claim Results (as shown in your design).
    *   Input area for medical details.

### Phase 5: Testing & Verification
1.  **Isolation Test**: Verify User A cannot access User B's files.
2.  **Claim Scenario Test**:
    *   Test case with 2 contracts (one exclusive, one inclusive).
    *   Test missing medical info (verify AI asks for it).
3.  **UI/UX Review**: Ensure flow matches the screenshot.

## 3. Key Features Detail
*   **Data Isolation**: Every database query and file access will be scoped by `user_id`.
*   **Smart Claims**: The AI will be instructed to output structured data (JSON) so the frontend can render the "Claim Result Cards" beautifully, rather than just raw text.

Shall we proceed with **Phase 1: Project Initialization**?