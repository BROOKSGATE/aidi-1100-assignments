# Container diagram: Queens above-median classifier

The main parts and how they connect, drawn with the
[C4 model](https://c4model.com/diagrams/container). In C4, a container is an
app or a data store, not a Docker container. A4 and A5 built it; in A5 the API
runs in a Docker container and reads the import's SQLite file. Choices and reasons are in [`A3.md`](A3/A3.md).

```mermaid
flowchart TB
  analyst(["<b>Acquisitions analyst</b><br/>[Person]<br/>Decides which homes get a full valuation"])

  subgraph system["Queens above-median classifier [Software system]"]
    api["<b>Prediction API</b><br/>[Container: FastAPI, A5]<br/>Returns a class, probability and reasons"]
    train["<b>Training pipeline</b><br/>[Container: Python, A4]<br/>Builds labels, trains and compares models"]
    features["<b>Feature builder</b><br/>[Component: Python, shared by A4 and A5]<br/>Turns an address and a date into features"]
    model[("<b>Trained model</b><br/>[Container: file]<br/>The one model scored on the holdout")]
    pluto[("<b>PLUTO 24v2</b><br/>[Container: CSV file]<br/>ZIP and home facts for each lot")]
    db[("<b>Imported data</b><br/>[Container: SQLite, A5]<br/>Checked lots and past sales")]
    sales[("<b>Queens sales</b><br/>[Container: Excel files]<br/>2024 and 2025 sales with prices")]
  end

  dcp["<b>NYC City Planning</b><br/>[External system]<br/>Publishes PLUTO"]
  dof["<b>NYC Finance</b><br/>[External system]<br/>Publishes the sales workbooks"]

  analyst -->|"sends address and sale date<br/>[JSON over HTTP]"| api
  train -->|"saves the winner as<br/>[file write]"| model
  model -->|"is loaded for scoring by<br/>[file read]"| api
  api -->|"asks for the home's features<br/>[Python call]"| features
  train -->|"asks for training features<br/>[Python call]"| features
  train -->|"reads prices for labels<br/>[file read]"| sales
  train -->|"finds lots and comparison sales in<br/>[file read]"| pluto
  db -->|"is built from<br/>[A5 import]"| pluto
  db -->|"is built from<br/>[A5 import]"| sales
  api -->|"finds the lot and past sales in<br/>[SQL, read only]"| db
  pluto -->|"was downloaded from<br/>[May 2024 release]"| dcp
  sales -->|"were downloaded from<br/>[2024 and 2025 files]"| dof

  classDef person fill:#1f4e79,stroke:#1f4e79,color:#ffffff
  classDef part fill:#dbe9f6,stroke:#1f4e79,color:#111111
  classDef shared fill:#fff2cc,stroke:#8a6d00,color:#111111
  classDef outside fill:#eeeeee,stroke:#666666,color:#111111,stroke-dasharray:5 3
  style system fill:#ffffff,stroke:#1f4e79
  class analyst person
  class api,train,model,pluto,sales,db part
  class features shared
  class dcp,dof outside
```

**Key**

| Looks like | Means |
|---|---|
| Dark blue, rounded | A person |
| Light blue box | An app we build |
| Light blue cylinder | A stored file |
| Yellow box | Code shared by training and serving, not an app of its own |
| Grey, dashed | Outside our system |
| Outer box | Everything that belongs to our system |
| Arrow | Read it as a sentence, from start to tip; `[…]` says how |

API = the address other programs send requests to. HTTP and JSON = how a
request travels and is written. CSV = a plain-text table.

## What it shows

- Training and serving use the same feature builder, so both calculate a feature the same way.
- The API never reads a price for the home itself: the analyst doesn't have one before the sale.
- July–December 2025 sales reach the API only as past comparison sales, through the feature builder.

## Not built

- Drift monitoring: left out of A5 (not in the A5 brief; see `A5/A5.md`).
- Hosting: the API runs in Docker on one machine; no cloud deploy.
