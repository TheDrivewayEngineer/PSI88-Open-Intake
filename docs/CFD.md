# R07 OpenFOAM airflow screening

This is a comparative CFD study of the R07 intake geometry, not physical flow-bench testing, dyno testing or pressure/thermal qualification.

![R07 study summary](R07_tests.png)

Selected values reported in the archived R07 results:

| Metric | Computed result |
| --- | ---: |
| Mean isolated-port flow at approximately 28 in H₂O | 303.0 CFM |
| Range of isolated-port flow | 282.7–319.8 CFM |
| Steady total-pressure loss at 1,000 CFM imposed inlet flow | 2.415 kPa (9.69 in H₂O) |
| Imposed-demand transient case | 6,000 rpm, 537 ci, 100% VE assumed |

The incompressible k-omega SST model used a 66,494-cell mesh at 6 mm spacing, reconstructed inlet cavity and sealed joints; it excluded the throttle blade, head ports, valves, combustion and heat. The transient prescribed equal cylinder-demand volumes rather than predicting cylinder filling. No mesh/time-step independence study was performed. These assumptions limit the study to qualitative and comparative interpretation; the results do not establish actual engine power, reversion, or a safe operating design.

[Download public OpenFOAM package](https://raw.githubusercontent.com/TheDrivewayEngineer/PSI88-Open-Intake/main/downloads/PSI88_R07_OpenFOAM_Inputs_and_Results.zip). It contains the original report, input geometry, mesh/setup scripts, original result CSVs and static plots. Full solved fields, monitor histories, logs and video were omitted from this smaller distribution. The original input data and CSV results have not been modified; the simulation was not re-run during packaging.
