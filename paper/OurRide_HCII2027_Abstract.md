# Our Ride: A Peer-to-Peer Two Wheeler Ride Sharing Application Addressing Sustainable Development Goals For Bangladeshi Youth Community

## Objective and Significance
In Bangladesh, urban youth face acute transit friction during daily commutes and local errands [1]. Commercial ride-hailing is prohibitively expensive, while rickshaws are unpredictable and cumulatively costly for multi-stop errands [1, 2]. We investigate how privately owned two-wheelers, idle during study or work hours, can become a shared community resource that generates owner income, provides affordable errand mobility for renters, and offers low-cost passenger rides [3]. Grounded in Sustainable HCI (SHCI), our work aligns with UN Sustainable Development Goals (SDGs): decent work (SDG 8, target 8.3), reduced inequalities (SDG 10, target 10.2), sustainable urban transport (SDG 11, target 11.2), and efficient resource use (SDG 12, target 12.2) [4]. Three research questions guide this inquiry: RQ1 on perceived earnings fairness in commission-free peer sharing; RQ2 on negotiating trust, asset security, and privacy under session-scoped tracking; and RQ3 on whether idle-window sharing expands vehicle access for errands without inducing motorized trips.

## Methodology/Approach
Adopting a design-led Research through Design (RtD) approach [5], we specified software requirements under IEEE Std 830 across Owners, Renters, and Passengers. The functional Progressive Web App (React 18, FastAPI, Supabase Realtime) implements four sustainability mechanisms:
1. Idle-window listing, synchronizing vehicle availability to owners' recurring study or work schedules [3];
2. Transparent pricing, decomposing fares into an hourly rate and a wear-and-tear fee to make vehicle depreciation visible [6];
3. Trip chaining, enabling renters to electively accept or counter-offer passenger rides along their errand routes [7];
4. Session-scoped GPS tracking, bounding live location broadcast strictly to active rentals with 10 km geofencing and pre/post photo verification to ensure asset security without continuous surveillance.

Table 1. How OurRide design mechanisms connect to SDG targets.
| Mechanism | Behaviour Supported | Expected Outcome | SDG Target |
|:---|:---|:---|:---|
| Idle-window listing | Sharing vehicles during study or work | Multiplies vehicle utility | SDG 12 (12.2) |
| Transparent pricing | Hourly rate plus visible wear fee | Fair peer earnings | SDG 8 (8.3) |
| Elective trip chaining | Carrying passengers on existing trips | Micro-income; occupancy | SDG 8 (8.3), 11 (11.2) |
| Session-scoped GPS | Active rental tracking; zero off-trip monitoring | Security with privacy | SDG 10 (10.2), 11 (11.2) |

![Fig. 1. Methodological workflow: from context scoping and requirements to four sustainability design mechanisms, prototype iterations, and empirical evaluation.](../figures/figure1_methodology_workflow.png)
*Fig. 1. Methodological workflow: from context scoping and requirements to four sustainability design mechanisms, prototype iterations, and empirical evaluation.*

## Results/Findings
Formative qualitative interviews with four diverse participants (P1–P4) validated the prototype and revealed critical socio-technical tensions. Vehicle owners (P1, P4) expressed acute theft anxiety, emphasizing that "insurance will be a big problem." Owners demanded mandatory government driving license verification, refundable security deposits, and live GPS tracking during rental sessions. Pre- and post-rental photo/video condition baselines resolved liability disputes over minor damages. For renters, P2 highlighted an errand-running mobility burden: daily reliance on rickshaws becomes tedious and expensive for repeated errands, while corporate e-scooters (SKOOT) failed due to fragile plastic construction, thoroughfare bans, and surge pricing (2–4 BDT/min). P2 welcomed peer rental and viewed trip-chaining as a "great deal" to subsidize errand costs. However, passenger P3, while distrusting reckless commercial drivers, strictly refused carrying passengers when renting ("safety first"). This empirical tension established that trip-chaining must remain strictly elective.

![Fig. 2. OurRide prototype screens: (a) Owner dashboard, (b) Renter dashboard, (c) Passenger confirmed ride, (d) booking-scoped chat privacy notice, and (e) session-scoped location tracking radius with geofencing alert.](../figures/figure2_prototype_screens.png)
*Fig. 2. OurRide prototype screens: (a) Owner dashboard, (b) Renter dashboard, (c) Passenger confirmed ride, (d) booking-scoped chat privacy notice, and (e) session-scoped location tracking radius with geofencing alert.*

## Contributions and Implications
This study advances Sustainable HCI by extending beyond environmental framing to economic and social pillars in resource-constrained communities [8]. We demonstrate how transparent pricing, idle-window scheduling, and session-bounded tracking unlock underutilized peer vehicles for local errand mobility without new fleet manufacturing, offering practical design principles for decentralized community micromobility in developing contexts.

## References
1. Alok, A.B., et al.: ‘Khep’: Contractual rides vs ride-sharing in Bangladesh. Proc. ACM COMPASS ’23, pp. 43–53 (2023). https://doi.org/10.1145/3588001.3609361
2. Nasrin, S.: Students’ mode choice behaviour in Dhaka. LNCE, vol. 45, pp. 299–310. Springer (2020). https://doi.org/10.1007/978-981-32-9042-6_24
3. Frenken, K., Schor, J.: Putting the sharing economy into perspective. Environ. Innov. Soc. Transit. 23, 3–10 (2017). https://doi.org/10.1016/j.eist.2017.01.003
4. Hansson, L.Å.E.J., et al.: A decade of sustainable HCI: connecting SHCI to SDGs. Proc. ACM CHI ’21, pp. 1–19 (2021). https://doi.org/10.1145/3411764.3445069
5. Zimmerman, J., et al.: Research through design as a method in HCI. Proc. ACM CHI ’07, pp. 493–502 (2007). https://doi.org/10.1145/1240624.1240704
6. Lee, M.K., et al.: Working with machines: algorithmic management on workers. Proc. ACM CHI ’15, pp. 1603–1612 (2015). https://doi.org/10.1145/2702123.2702548
7. Furuhata, M., et al.: Ridesharing: state-of-the-art and future directions. Transp. Res. Part B 57, 28–46 (2013). https://doi.org/10.1016/j.trb.2013.08.012
8. Dillahunt, T.R., Malone, A.R.: The promise of the sharing economy in disadvantaged communities. Proc. ACM CHI ’15, pp. 2285–2294 (2015). https://doi.org/10.1145/2702123.2702189
