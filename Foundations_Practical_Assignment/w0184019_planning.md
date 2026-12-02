```mermaid```

flowchart TD
A([Start Program]) --> B[Load Starter Inventory Data]
    B --> C{Display Menu}

    C -->|Check Out Equipment| D[Enter Item ID and Borrower Name]
    D --> E{Item Exists and Stock Available?}
    E -->|Yes| F[Decrease Inventory Count]
    F --> G[Add Record to Active Loans]
    G --> C
    E -->|No| H[Show Error Message]
    H --> C

    C -->|Return Equipment| I[Enter Item ID]
    I --> J{Active Loan Found?}
    J -->|Yes| K[Increase Inventory Count]
    K --> L[Remove Loan Record]
    L --> C
    J -->|No| M[Show Error Message]
    M --> C

    C -->|Display Inventory| N[Show Inventory List]
    N --> C

    C -->|Display Active Loans| O[Show Active Loan List]
    O --> C

    C -->|Exit| P([End Program])

    C -->|Invalid Choice| Q[Show Invalid Option Message]
    Q --> C

    D -.-> R[try/except Input Validation]
    I -.-> R