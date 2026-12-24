# Rain and storm comparison

The MLE reproduction uses the IWA open-loop setup. Units in the following table are mg N/L for concentrations and kg N for the seven-day cumulative discharge. MAE is relative to the IWA public-code replay.

| Scenario | Implementation | TN MAE | Ammonium MAE | TN peak and time | Ammonium peak and time | Total TN discharge |
| --- | --- | ---: | ---: | --- | --- | ---: |
| Rain | IWA replay | — | — | 19.217, day 7 15:15 | 10.173, day 10 16:15 | 2,387.03 |
| Rain | Complete mixing | 0.5096 | 0.7462 | 17.964, day 11 15:00 | 9.251, day 11 02:45 | 2,406.42 |
| Rain | Ten layers | 0.0093 | 0.0078 | 19.201, day 7 15:15 | 10.185, day 10 16:15 | 2,386.02 |
| Storm | IWA replay | — | — | 19.282, day 8 15:15 | 10.735, day 9 05:30 | 2,184.55 |
| Storm | Complete mixing | 0.5494 | 0.8079 | 18.145, day 10 14:30 | 10.274, day 9 04:00 | 2,204.74 |
| Storm | Ten layers | 0.0096 | 0.0090 | 19.273, day 8 15:15 | 10.750, day 9 05:30 | 2,183.53 |

## Storm reference gate

The unchanged protocol tests seven criteria against the replay. The ten-layer option met all seven and complete mixing met the cumulative TN criterion. Four of the nine original Appendix 4 reference checks passed. The Appendix 4 final confirmation remains inconclusive.

The 2008 Appendix 4 lists 5.6810 mg N/L of flow-weighted ammonium. The separately published *May 21 2009* MATLAB/Simulink results shipped with the code report 5.3493 mg N/L. The local replay gave 5.3494 mg N/L. All nine indicators were within 0.002% of the 2009 table. A factor behind the 2008-to-2009 change was not identified. See the exact locators in [source.yaml](source.yaml).

The same release table lists a rain ammonium average of 4.9819 mg N/L. The rain replay reproduced it and the other eight aggregate indicators to within 0.002%. This is a retrospective cross-check.

## Rain peak mechanism

When the higher inflow ended at day 10 10:15, nitrification remained weaker in the rain run. From then until the effluent peak at day 10 16:15, the five tanks formed 167.6 kg of oxidized nitrogen in the dry run and 149.2 kg in the rain run. In O3, the difference in the integrated net biological term added 1.63 mg N/L to the rain-minus-dry concentration difference, while the transport term reduced it by 0.49 mg N/L.

The same afternoon, the clarifier inlet peak led the effluent peak by 3.5 hours in both runs. In a conditional clarifier-only calculation using the two inlet concentration histories and the two flow histories, the +1.05 mg N/L wet-minus-dry effluent peak difference was almost entirely associated with the inlet concentration history. At that time, changing the clarifier flow history itself shifted the result by less than 0.01 mg N/L. This decomposition is specific to the defined open-loop benchmark and does not support claims about full-scale plant performance.


