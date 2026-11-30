# Our Ride: A Peer-to-Peer Two Wheeler Ride Sharing Application Addressing Sustainable Development Goals For Bangladeshi Youth Community

## Objective and Significance
Bangladeshi urban youth face costly commercial ride-hailing and unpredictable rickshaws that accumulate expenses across daily commutes and multi-stop local errands [1, 2]. We investigate how private two-wheelers, idle during study or work, can become a shared community resource generating owner income, affordable renter errand mobility, and low-cost passenger rides [3]. Grounded in Sustainable HCI (SHCI), this work targets UN Sustainable Development Goals (SDGs): decent work (SDG 8.3), reduced inequalities (SDG 10.2), sustainable transport (SDG 11.2), and resource efficiency (SDG 12.2) [4]. Three research questions guide this study: RQ1 on perceived fairness of commission-free peer earnings; RQ2 on balancing trust, asset security, and privacy under session-scoped tracking; and RQ3 on whether idle-window sharing expands errand access without inducing motorized trips.

## Methodology/Approach
Using Research through Design (RtD) [5], we specified IEEE Std 830 requirements for Owners, Renters, and Passengers. Our Progressive Web App (React 18, FastAPI, Supabase Realtime) implements four sustainability mechanisms:
1. Idle-window listing, aligning vehicle availability with owners' recurring study or work schedules [3];
2. Transparent pricing, separating hourly fares from a wear-and-tear fee to expose vehicle depreciation [6];
3. Trip chaining, letting renters electively accept or counter-offer passenger rides along errand routes [7];
4. Session-scoped GPS, limiting live tracking strictly to active rentals with 10 km geofencing and pre/post verification, preventing continuous surveillance.

Table 1. Design mechanisms and SDG targets.
| Mechanism | Behaviour Supported | Expected Outcome | SDG Target |
|:---|:---|:---|:---|
| Idle-window listing | Sharing during study or work | Higher vehicle utility | SDG 12 (12.2) |
| Transparent pricing | Hourly rate plus wear fee | Fair peer earnings | SDG 8 (8.3) |
| Elective trip chaining | Co-riding existing trips | Micro-income; occupancy | SDG 8 (8.3), 11 (11.2) |
| Session-scoped GPS | Active-only rental tracking | Security with privacy | SDG 10 (10.2), 11 (11.2) |

![Fig. 1. Methodological workflow](../figures/figure1_methodology_workflow.png)
*Fig. 1. Methodological workflow from context scoping and requirements to sustainability mechanisms and empirical evaluation.*

## Results/Findings
Contextual interviews with four participants (P1–P4) revealed critical socio-technical tensions. Owner P1 voiced acute theft and damage anxiety ("insurance will be a big problem"), demanding license checks, refundable deposits, pre/post condition videos, and live rental GPS. Owner P4 instead flagged compliance friction ("regulatory kechal") around ride-sharing checklists and peak-hour supply-demand overlap when both owners and renters travel, while praising institutional verification for "accountability." Renter P2 noted repeated errands make rickshaws costly, whereas corporate e-scooters (SKOOT) failed via fragile plastic frames, road bans, and surge rates (2–4 BDT/min); P2 welcomed peer rental and trip-chaining as a "great deal." Conversely, passenger P3 distrusted reckless commercial riders and refused carrying passengers ("safety first"), establishing that trip-chaining must remain elective.

![Fig. 2. OurRide prototype screens](../figures/figure2_prototype_screens.png)
*Fig. 2. Prototype screens: (a) Owner dashboard, (b) Renter dashboard, (c) Passenger confirmed ride, (d) booking-scoped chat privacy notice, and (e) session-scoped location tracking radius.*

## Contributions and Implications
This study advances Sustainable HCI beyond environmental framing to economic and social equity in resource-constrained communities [8]. Transparent pricing, idle-window scheduling, and session-bounded tracking unlock idle peer vehicles for local errand mobility without new manufacturing, offering design principles for community micromobility.

## References
1. Alok, A.B., et al.: ‘Khep’: Exploring Factors that Influence The Preference of Contractual Rides to Ride-Sharing Apps in Bangladesh. Proc. ACM COMPASS ’23, pp. 43–53 (2023). https://doi.org/10.1145/3588001.3609361
2. Nasrin, S.: Private University Students’ Mode Choice Behaviour for Travel to University: Analysis in the Context of Dhaka City. LNCE, vol. 45, pp. 299–310. Springer (2020). https://doi.org/10.1007/978-981-32-9042-6_24
3. Frenken, K., Schor, J.: Putting the sharing economy into perspective. Environ. Innov. Soc. Transit. 23, 3–10 (2017). https://doi.org/10.1016/j.eist.2017.01.003
4. Hansson, L.Å.E.J., et al.: A Decade of Sustainable HCI: Connecting SHCI to the Sustainable Development Goals. Proc. ACM CHI ’21, pp. 1–19 (2021). https://doi.org/10.1145/3411764.3445069
5. Zimmerman, J., et al.: Research through design as a method for interaction design research in HCI. Proc. ACM CHI ’07, pp. 493–502 (2007). https://doi.org/10.1145/1240624.1240704
6. Lee, M.K., et al.: Working with Machines: The Impact of Algorithmic and Data-Driven Management on Human Workers. Proc. ACM CHI ’15, pp. 1603–1612 (2015). https://doi.org/10.1145/2702123.2702548
7. Furuhata, M., et al.: Ridesharing: The state-of-the-art and future directions. Transp. Res. Part B 57, 28–46 (2013). https://doi.org/10.1016/j.trb.2013.08.012
8. Dillahunt, T.R., Malone, A.R.: The Promise of the Sharing Economy among Disadvantaged Communities. Proc. ACM CHI ’15, pp. 2285–2294 (2015). https://doi.org/10.1145/2702123.2702189
