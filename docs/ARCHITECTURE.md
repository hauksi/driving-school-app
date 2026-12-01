# Icelandic Driving Theory Test App - Architecture Diagram

```mermaid
graph TD
    A[User] --> B[Frontend App]
    B --> C[State Manager]
    C --> D[Local Storage/IndexedDB]
    C --> E[API Gateway]
    E --> F[Backend Services]
    F --> G[Database]
    F --> H[Cache Layer]
    
    subgraph "Frontend Layer"
        B
        C
    end
    
    subgraph "Backend Layer"
        F
        G
        H
    end
    
    subgraph "Data Layer"
        D
        G
        H
    end
    
    style A fill:#4A90E2,stroke:#333
    style B fill:#7ED321,stroke:#333
    style C fill:#F5A623,stroke:#333
    style D fill:#E67E22,stroke:#333
    style E fill:#9B59B6,stroke:#333
    style F fill:#3498DB,stroke:#333
    style G fill:#2ECC71,stroke:#333
    style H fill:#F1C40F,stroke:#333
```

This diagram shows the architecture of the Icelandic driving theory test application with its key components and data flows.

The application follows a clear separation of concerns:
1. **User Interface Layer**: The React frontend with state management
2. **Data Layer**: Local storage and database for persistent data
3. **Backend Services**: FastAPI backend with database and caching
4. **API Gateway**: Entry point for all API requests

The system supports offline capabilities through local storage and IndexedDB, with automatic synchronization when online.