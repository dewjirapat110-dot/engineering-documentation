# Engineering lessons learned

## Model fidelity

An ideal switch isolates the energy-transfer mechanism. A first-order analytical model estimates ripple and loss under explicit assumptions. The approximate IRLZ44N_APPROX VDMOS in [EXP-07](experiment-07-setup.md) makes duty sweeps practical. The more detailed [EXP-08 equivalent circuit](experiment-08-setup.md) changes the predicted operating point. More digits in either solver output cannot correct an uncertain resistance or establish physical accuracy. Bench measurements must test the predictions under recorded conditions.

## Purpose-driven simulation

Before starting a sweep, record the question, the decision it affects, the acceptance criterion and the stopping condition. For example, [EXP-02](experiment-02.md) brought output close to 12 V but current ripple exceeded 30%. Once the 82 µH candidate missed the ripple target near rated output, further duty refinement could wait. [EXP-03](experiment-03.md) varied inductance instead.

## Efficient engineering workflow

The project developed the theory and LTspice measurement methods before selecting commercial parts.

    Theoretical study
    ↓ Approximate component modeling
    ↓ Exploratory simulation
    ↓ Commercial component selection
    ↓ Component-based verification

For future projects, check model suitability earlier so each simulation can resolve a specific design decision.

    Define requirements
    ↓ First-order calculations
    ↓ Select candidate components
    ↓ Validate model suitability
    ↓ Targeted simulation
    ↓ Detailed schematic and protection design
    ↓ Hardware prototype
    ↓ Experimental validation
    ↓ Design iteration

## Avoiding premature optimization

[EXP-08A](experiment-08a.md) placed the earlier 71.5% command outside the provisional voltage band. Several losses changed together, so the shift cannot be assigned to the MOSFET alone. Fine tuning before checking device models, winding DCR and source impedance risks repeating the sweep. The earlier work still established useful sensitivity trends and a repeatable way to compare operating points.

## Simulation versus hardware

A current minimum above zero supports CCM in that run. It cannot establish saturation margin during startup. Measure source sag, startup peaks, component temperature and auxiliary draw on the prototype, then compare against the [verification matrix](verification.md) before revising the design.
