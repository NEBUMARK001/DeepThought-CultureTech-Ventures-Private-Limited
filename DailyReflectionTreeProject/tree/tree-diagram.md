# Reflection Tree Diagram

```mermaid
graph TD
    %% Start
    START((START)) --> A1_OPEN

    %% Axis 1: Locus of Control
    subgraph Axis 1: Locus of Control
        A1_OPEN{How was today?}
        A1_OPEN -- "Smooth / Productive" --> A1_D1_HIGH[Route High]
        A1_OPEN -- "Bumpy / Heavy" --> A1_D1_LOW[Route Low]
        
        A1_D1_HIGH --> A1_Q_AGENCY_HIGH{What made it happen?}
        A1_D1_LOW --> A1_Q_AGENCY_LOW{First instinct on roadblock?}
        
        A1_Q_AGENCY_HIGH -- Internal / External --> A1_D2{Check Dominant Locus}
        A1_Q_AGENCY_LOW -- Internal / External --> A1_D2
        
        A1_D2 -- "Internal >= External" --> A1_R_INT(Reflection: Agency & Resilience)
        A1_D2 -- "External > Internal" --> A1_R_EXT(Reflection: Outward Focus)
    end

    A1_R_INT --> BRIDGE_1_2((Bridge 1-2))
    A1_R_EXT --> BRIDGE_1_2

    %% Axis 2: Orientation
    subgraph Axis 2: Orientation
        BRIDGE_1_2 --> A2_OPEN{Where did your mind go?}
        A2_OPEN -- "Why didn't they? / Frustrated" --> A2_D1_ENT[Route Entitlement]
        A2_OPEN -- "Clear enough? / Stepped in" --> A2_D1_CON[Route Contribution]

        A2_D1_ENT --> A2_Q_ENTITLE{What feels true?}
        A2_D1_CON --> A2_Q_CONTRIB{Primary motivation?}

        A2_Q_ENTITLE -- Entitlement / Contribution --> A2_D2{Check Dominant Orientation}
        A2_Q_CONTRIB -- Entitlement / Contribution --> A2_D2

        A2_D2 -- "Contribution >= Entitlement" --> A2_R_CONTRIB(Reflection: Organizational Trust)
        A2_D2 -- "Entitlement > Contribution" --> A2_R_ENTITLE(Reflection: Exhausting to Measure)
    end

    A2_R_CONTRIB --> BRIDGE_2_3((Bridge 2-3))
    A2_R_ENTITLE --> BRIDGE_2_3

    %% Axis 3: Radius
    subgraph Axis 3: Radius
        BRIDGE_2_3 --> A3_OPEN{Who was at the center?}
        A3_OPEN -- "Me" --> A3_D1_SELF[Route Self]
        A3_OPEN -- "Team / Colleague / Customer" --> A3_D1_ALTRO[Route Altro]

        A3_D1_SELF --> A3_Q_SELF{How does it look now?}
        A3_D1_ALTRO --> A3_Q_ALTRO{How did wider perspective affect you?}

        A3_Q_SELF -- Self / Altro --> A3_D2{Check Dominant Radius}
        A3_Q_ALTRO -- Self / Altro --> A3_D2

        A3_D2 -- "Altro >= Self" --> A3_R_ALTRO(Reflection: Shared Purpose)
        A3_D2 -- "Self > Altro" --> A3_R_SELF(Reflection: World Shrinks)
    end

    A3_R_ALTRO --> SUMMARY
    A3_R_SELF --> SUMMARY

    %% End
    SUMMARY((SUMMARY)) --> END((END))
```
