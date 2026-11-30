import re

draft_text = """# Our Ride: A Peer-to-Peer Two Wheeler Ride Sharing Application Addressing Sustainable Development Goals For Bangladeshi Youth Community

## Objective and Significance
In Bangladesh, urban youth face acute transit challenges navigating daily commutes and local errand-running trips [1]. Commercial ride-hailing is prohibitively expensive, while traditional rickshaws are unpredictable and cumulatively costly for multi-stop errands [1, 2]. This paper investigates how privately owned two-wheelers, which remain idle during study or work hours, can become a shared community resource that generates income for owners, provides affordable mobility for renters running errands, and offers low-cost rides for passengers [3]. Grounded in Sustainable HCI (SHCI), our work maps directly to United Nations Sustainable Development Goals (SDGs): decent work (SDG 8, target 8.3), reduced inequalities (SDG 10, target 10.2), sustainable urban transport (SDG 11, target 11.2), and efficient resource use (SDG 12, target 12.2) [4]. Three research questions guide this inquiry: RQ1: How do owners, renters, and passengers in a youth community perceive earnings fairness under commission-free peer vehicle sharing? RQ2: How do users negotiate trust, asset security, and privacy when sharing incorporates session-scoped GPS tracking versus surveillance? RQ3: Can idle-window sharing increase vehicle utilization and errand-running access without inducing motorized trips?

## Methodology/Approach
Following a design-led Research through Design (RtD) approach [5], we established software requirements under IEEE Std 830 addressing three marketplace roles: Owners who list vehicles, Renters who book them hourly, and Passengers who request point-to-point hops. The functional Progressive Web App (React 18, FastAPI, Supabase Realtime) incorporates four sustainability design mechanisms:
1. Idle-window listing, synchronizing vehicle availability to owners' recurring study or work schedules [3];
2. Transparent pricing, decomposing fares into an hourly rate and a wear-and-tear fee to make vehicle depreciation visible [6];
3. Trip chaining, allowing renters to electively accept or counter-offer passenger ride requests along their route [7];
4. Session-scoped GPS tracking and geofencing, restricting real-time location broadcast strictly to active rental sessions, backed by pre/post photo verification, to ensure asset protection while preventing continuous surveillance.

Table 1. How OurRide design mechanisms connect to SDG targets.
| Design mechanism | Behaviour supported | Expected outcome | SDG target |
| Idle-window listing | Sharing vehicles during study or work hours | Multiplies vehicle utility per unit | SDG 12 (12.2) |
| Transparent pricing | Hourly rate plus explicit wear-and-tear fee | Fair, sustained peer earnings | SDG 8 (8.3) |
| Elective trip chaining | Carrying passengers on trips already made | Micro-income; higher seat occupancy | SDG 8 (8.3), SDG 11 (11.2) |
| Session-scoped GPS & geofence | Active rental tracking; zero off-trip monitoring | High asset security and renter privacy | SDG 10 (10.2), SDG 11 (11.2) |

Fig. 1. Methodological workflow: from context scoping and requirements to four sustainability design mechanisms, prototype iterations, and empirical evaluation.

## Results/Findings
Formative qualitative interviews with four diverse participants (P1–P4) validated the prototype and revealed critical socio-technical tensions. Vehicle owners (P1, P4) expressed acute theft anxiety, emphasizing that "insurance will be a big problem." Owners required mandatory government driving license verification, refundable security deposits, and live GPS tracking during rental sessions. Pre- and post-rental photo/video condition baselines resolved liability disputes over minor scratches. For renters, P2 highlighted an errand-running mobility burden: daily reliance on rickshaws becomes tedious and expensive for multi-stop errands, while corporate e-scooters (SKOOT) failed due to fragile plastic construction, thoroughfare bans, and surge pricing (2–4 BDT/min). P2 welcomed peer rental and viewed trip-chaining as a "great deal" to subsidize errand costs. However, passenger P3, while distrusting reckless commercial drivers, strictly refused carrying passengers when renting ("safety first"). This empirical tension established that trip-chaining must remain elective rather than mandatory.

Fig. 2. OurRide prototype screens: (a) Owner dashboard, (b) Renter dashboard, (c) Passenger confirmed ride, (d) booking-scoped chat privacy notice, and (e) session-scoped location tracking radius with geofencing alert.

## Contributions and Implications
This study advances Sustainable HCI by expanding beyond environmental framing to economic and social pillars in resource-constrained communities [8]. Our contribution demonstrates how transparent pricing, idle-window scheduling, and session-bounded tracking unlock underutilized peer vehicles for local errand mobility without requiring new fleet manufacturing. These findings offer practical interaction design principles for decentralized, privacy-preserving community micromobility systems in developing contexts.

## References
1. Alok, A.B., Sakib, H., Ullah, S.A., Huq, F., Ghosh, R., Mondal, J.J., Sakif, M.S.I., Noor, J.: ‘Khep’: Exploring factors that influence the preference of contractual rides to ride-sharing apps in Bangladesh. In: Proc. ACM COMPASS ’23, pp. 43–53 (2023). https://doi.org/10.1145/3588001.3609361
2. Nasrin, S.: Private university students’ mode choice behaviour for travel to university: analysis in the context of Dhaka City. In: Mathew, T.V., et al. (eds.) Transportation Research. LNCE, vol. 45, pp. 299–310. Springer, Singapore (2020). https://doi.org/10.1007/978-981-32-9042-6_24
3. Frenken, K., Schor, J.: Putting the sharing economy into perspective. Environ. Innov. Soc. Transit. 23, 3–10 (2017). https://doi.org/10.1016/j.eist.2017.01.003
4. Hansson, L.Å.E.J., Cerratto Pargman, T., Pargman, D.S.: A decade of sustainable HCI: connecting SHCI to the sustainable development goals. In: Proc. ACM CHI ’21, pp. 1–19 (2021). https://doi.org/10.1145/3411764.3445069
5. Zimmerman, J., Forlizzi, J., Evenson, S.: Research through design as a method for interaction design research in HCI. In: Proc. ACM CHI ’07, pp. 493–502 (2007). https://doi.org/10.1145/1240624.1240704
6. Lee, M.K., Kusbit, D., Metsky, E., Dabbish, L.: Working with machines: the impact of algorithmic and data-driven management on human workers. In: Proc. ACM CHI ’15, pp. 1603–1612 (2015). https://doi.org/10.1145/2702123.2702548
7. Furuhata, M., Dessouky, M., Ordóñez, F., Brunet, M.-E., Wang, X., Koenig, S.: Ridesharing: the state-of-the-art and future directions. Transp. Res. Part B Methodol. 57, 28–46 (2013). https://doi.org/10.1016/j.trb.2013.08.012
8. Dillahunt, T.R., Malone, A.R.: The promise of the sharing economy among disadvantaged communities. In: Proc. ACM CHI ’15, pp. 2285–2294 (2015). https://doi.org/10.1145/2702123.2702189
"""

def count_words(text):
    clean_lines = []
    for line in text.strip().split('\n'):
        l = line.strip()
        if l.startswith('|') and l.endswith('|'):
            cells = [c.strip() for c in l.split('|') if c.strip() and not set(c.strip()).issubset({'-', ':'})]
            clean_lines.append(' '.join(cells))
        elif set(l).issubset({'-', '=', '#', ' '}):
            continue
        else:
            l = re.sub(r'^#+\s*', '', l)
            clean_lines.append(l)
    
    full_text = ' '.join(clean_lines)
    tokens = [w for w in full_text.split() if w]
    return len(tokens), tokens

if __name__ == '__main__':
    total, tokens = count_words(draft_text)
    print(f"Total Word Count: {total} words")
    sections = draft_text.split('## ')
    print('Title + preamble:', count_words(sections[0])[0], 'words')
    for s in sections[1:]:
        name = s.split('\n')[0]
        cnt = count_words(s)[0]
        print(f'{name}: {cnt} words')
