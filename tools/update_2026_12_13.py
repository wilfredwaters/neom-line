"""One-off: add the WSJ, BBC, ALQST, video, eviction, prison and execution
material of 13 Dec 2026 to data/story.json. Kept for the record; rerunning
it on the updated file is refused."""
import json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
P = ROOT / 'data/story.json'
d = json.loads(P.read_text())
if 'tunnels' in {e['id'] for e in d['events']}:
    sys.exit('already updated')

G = {l.split()[0]: l.split()[1] for l in (ROOT / 'data/wsj_gift_links.txt').read_text().splitlines() if l.strip()}
UN = 'https://spcommreports.ohchr.org/TMResultsBase/DownLoadPublicCommunicationFile?gId='
YT = 'https://www.youtube.com/watch?v='

# --- Views: close views of each village, from the footprints' centroids ---
d['views'].update({
    'khuraybah': {'lat': 28.0671, 'lon': 35.1806, 'km': 4.5, 'pitch': -62},
    'sharma': {'lat': 28.0315, 'lon': 35.2456, 'km': 5, 'pitch': -62},
    'gayal': {'lat': 28.1586, 'lon': 35.0362, 'km': 5, 'pitch': -62},
    'europe': {'lat': 38, 'lon': 22, 'km': 5200, 'pitch': -85},
    'resettle': {'lat': 27.85, 'lon': 35.9, 'km': 330, 'pitch': -65},
})

# --- Places -----------------------------------------------------------------
d['places']['jeddah'].update({'lat': 21.8525, 'lon': 39.1325, 'note': 'from Wikipedia'})
d['places'].update({
    'three': {'name': 'The three villages', 'lat': 28.085, 'lon': 35.15, 'kind': 'hidden'},
    'muwaylih': {'name': 'al-Muwaylih', 'lat': 27.6931, 'lon': 35.4835, 'kind': 'resettle'},
    'shuwaq': {'name': 'Shuwaq', 'lat': 27.4014, 'lon': 36.4904, 'kind': 'resettle'},
    'london': {'name': 'London', 'lat': 51.5072, 'lon': -0.1276, 'kind': 'hidden'},
    'appealcourt': {'name': 'Specialized Criminal Court of Appeal, Riyadh', 'lat': 24.69, 'lon': 46.72, 'kind': 'court', 'note': 'shown in Riyadh; exact building not used'},
    'supreme': {'name': 'Supreme Court, Riyadh', 'lat': 24.72, 'lon': 46.64, 'kind': 'court', 'note': 'shown in Riyadh; exact building not used'},
    'deera': {'name': 'Deera Square, Riyadh', 'lat': 24.6309, 'lon': 46.7118, 'kind': 'exec'},
    'xtabuk': {'name': 'Tabuk', 'lat': 28.385, 'lon': 36.555, 'kind': 'exec'},
    'xmecca': {'name': 'Mecca', 'lat': 21.40, 'lon': 39.85, 'kind': 'exec'},
    'xeast': {'name': 'Eastern Province', 'lat': 26.43, 'lon': 50.10, 'kind': 'exec'},
})

# --- Letters to the eight states: to each capital ------------------------
d['states'] = [
    {'id': 'usa', 'name': 'United States', 'city': 'Washington', 'lat': 38.9072, 'lon': -77.0369, 'g': 28021, 'ref': 'UA USA 10/2023'},
    {'id': 'esp', 'name': 'Spain', 'city': 'Madrid', 'lat': 40.4168, 'lon': -3.7038, 'g': 28023, 'ref': 'UA ESP 3/2023'},
    {'id': 'aus', 'name': 'Australia', 'city': 'Canberra', 'lat': -35.2809, 'lon': 149.13, 'g': 28028, 'ref': 'UA AUS 1/2023'},
    {'id': 'chn', 'name': 'China', 'city': 'Beijing', 'lat': 39.9042, 'lon': 116.4074, 'g': 28029, 'ref': 'UA CHN 3/2023'},
    {'id': 'deu', 'name': 'Germany', 'city': 'Berlin', 'lat': 52.52, 'lon': 13.405, 'g': 28038, 'ref': 'UA DEU 2/2023'},
    {'id': 'nld', 'name': 'the Netherlands', 'city': 'Amsterdam', 'lat': 52.3676, 'lon': 4.9041, 'g': 28039, 'ref': 'UA NLD 1/2023'},
    {'id': 'kor', 'name': 'South Korea', 'city': 'Seoul', 'lat': 37.5665, 'lon': 126.978, 'g': 28040, 'ref': 'UA KOR 3/2023'},
    {'id': 'gbr', 'name': 'the United Kingdom', 'city': 'London', 'lat': 51.5072, 'lon': -0.1276, 'g': 28041, 'ref': 'UA GBR 11/2023'},
]

# --- Sources ----------------------------------------------------------------
S = d['sources']
S['bbc2024'] = {'name': 'BBC Verify, Merlyn Thomas and Lara El Gibaly, 9 May 2024', 'url': 'https://www.bbc.com/news/world-middle-east-68945445'}
S.update({
    'bbc2020': {'name': 'BBC, Frank Gardner, 23 Apr 2020', 'url': 'https://www.bbc.com/news/world-middle-east-52375343'},
    'wsj2019': {'name': 'WSJ, 25 Jul 2019: A prince’s $500 billion desert dream', 'url': G['1']},
    'wsj2020': {'name': 'WSJ, 20 Apr 2020: Saudi residents push back', 'url': G['1b']},
    'wsj2021': {'name': 'WSJ, 1 May 2021: Neom tests his builders', 'url': G['2']},
    'wsj2022exec': {'name': 'WSJ, 31 May 2022: Expatriate executives flee', 'url': G['3']},
    'wsj2022line': {'name': 'WSJ, 23 Jul 2022: A skyscraper that stretches for 75 miles', 'url': G['4']},
    'wsj2022bars': {'name': 'WSJ, 17 Sep 2022: Wine bars at Neom', 'url': G['5']},
    'wsj2022bond': {'name': 'WSJ, 6 Oct 2022: Wealth fund joins 100-year bond club', 'url': G['7']},
    'wsj2022pay': {'name': 'WSJ, 11 Oct 2022: Million-dollar salaries', 'url': G['8']},
    'wsj2024cash': {'name': 'WSJ, 20 Feb 2024: Megaprojects sap Saudi cash', 'url': G['9']},
    'wsj2024check': {'name': 'WSJ, 7 May 2024: Neom gets a reality check', 'url': G['10']},
    'wsj2024bosses': {'name': 'WSJ, 11 Sep 2024: Executives behaving badly', 'url': G['11']},
    'wsj2024ceo': {'name': 'WSJ, 12 Nov 2024: Neom’s CEO leaves', 'url': G['12']},
    'wsj2024money': {'name': 'WSJ, 14 Nov 2024: Not enough money', 'url': G['13']},
    'wsj2024hazard': {'name': 'WSJ, 28 Dec 2024: A hazard for workers', 'url': G['14']},
    'wsj2025wrong': {'name': 'WSJ, 9 Mar 2025: What went wrong at Neom', 'url': G['15']},
    'wsj2026ski': {'name': 'WSJ, 26 Mar 2026: Skiing plan halted', 'url': G['17']},
    'wsj2026vision': {'name': 'WSJ, 5 Apr 2026: Grand vision slams into reality', 'url': G['18']},
    'alqstletter2020': {'name': 'ALQST open letter to BCG, McKinsey, Oliver Wyman, 2 Jun 2020', 'url': 'https://www.alqst.org/en/post/open-letter-NEOM-project'},
    'alqst2022': {'name': 'ALQST, 10 Oct 2022: Death sentences', 'url': 'https://www.alqst.org/en/post/death-sentences-for-men-who-refused-to-make-way-for-neom'},
    'alqst2023upheld': {'name': 'ALQST, 24 Jan 2023: Death sentences upheld', 'url': 'https://www.alqst.org/en/post/death-sentences-upheld-for-three-men-who-resisted-neom-project'},
    'alqst2023report': {'name': 'ALQST report, The Dark Side of Neom, Feb 2023', 'url': 'https://www.alqst.org/uploads/the-dark-side-of-neom-expropriation-expulsion-and-prosecution-en.pdf'},
    'alqst2024': {'name': 'ALQST, 19 Nov 2024: Neom, the disturbing facts', 'url': 'https://www.alqst.org/en/post/neom-the-disturbing-facts-exposed'},
    'itv2024': {'name': 'ITV, Kingdom Uncovered: Inside Saudi Arabia, Oct 2024 (UK only)', 'url': 'https://www.itv.com/watch/kingdom-uncovered-inside-saudi-arabia/10a5475a0001B/10a5475a0001'},
    'meed2026': {'name': 'MEED: Neom cancels The Line tunnels contracts', 'url': 'https://www.meed.com/neom-officially-cancels-the-line-tunnels-contracts'},
    'zawya2026': {'name': 'Zawya: Hyundai E&C says Neom tunnel contract ended', 'url': 'https://www.zawya.com/en/projects/construction/hyundai-ec-says-neom-tunnel-work-contract-terminated-sf9j9i1z'},
    'railpro2026': {'name': 'Railway Pro: Neom cancels Webuild high-speed line', 'url': 'https://www.railwaypro.com/wp/neom-cancels-high-speed-railway-built-by-webuild/'},
    'okaz2026': {'name': 'Okaz: execution in Tabuk region, 13 Jul 2026 (Arabic)', 'url': 'https://www.okaz.com.sa/local/na/2256788'},
    'khaleej2026': {'name': 'Khaleej Times: five executed for terrorism, Eastern Province, Oct 2026', 'url': 'https://www.khaleejtimes.com/gulf/saudi-arabia-executes-convicted-terrorism-eastern-province'},
    'deerawiki': {'name': 'Wikipedia: Deera Square', 'url': 'https://en.wikipedia.org/wiki/Deera_Square'},
    'cpwiki': {'name': 'Wikipedia: Capital punishment in Saudi Arabia', 'url': 'https://en.wikipedia.org/wiki/Capital_punishment_in_Saudi_Arabia'},
    'alqstemail': {'name': 'ALQST, email to the map’s author, 9 Nov 2026', 'url': ''},
    'ytabuanas': {'name': 'YouTube: Abu Anas al-Huwaiti, “The Howeitat against displacement in NEOM”, 2020', 'url': YT + '0kt4fyZxsWc'},
    'ytgreen': {'name': 'YouTube: “The murder of Abdul Rahim al-Hwaiti”, 2020 (the video the BBC embedded)', 'url': YT + 'f8Mp_CKbjdE'},
    'ytbbcarabic': {'name': 'YouTube: BBC News Arabic, “Victim or wanted?”, 2020', 'url': YT + 'DS1zLBEYZuU'},
    'ytekhbariya': {'name': 'YouTube: Al Ekhbariya (Saudi state TV), State Security statement, 2020', 'url': YT + 'vqJ_gVUJ3zM'},
    'ytfamily': {'name': 'YouTube: Yaqza Plus, “The Huwaiti family: a detainee’s tale”, Dec 2026', 'url': YT + 'FiYjBey14Sc'},
})

# --- Events -----------------------------------------------------------------
E = {e['id']: e for e in d['events']}
V = ['khuraybah', 'sharma', 'gayal']

E['told'].update(threats=V, text='The province tells the people of al-Khuraybah, Sharma and Gayal they will be evicted for NEOM. At a public meeting on 7 January they say no. Within two weeks committees put up signs: register your land, and give it up.', src=['un2020', 'un2023', 'alqst2023report'])
E['raids'].update(evictions=V, relocate=[['three', 'tabuk'], ['three', 'duba'], ['three', 'muwaylih'], ['three', 'shuwaq']],
    text='Special Forces raid the homes of people who refuse, sometimes more than 40 armored vehicles at a time. At least 20 are arrested. Families start to leave. Asking to rebuild nearby is refused; most end up between Tabuk and Duba, many in Tabuk’s poorer districts.',
    src=['un2020', 'alqst2023report', 'itv2024'], link={'url': S['itv2024']['url'], 'label': 'ITV documentary (UK only)'})
E['refuse'].update(video={'yt': '0kt4fyZxsWc', 'label': 'His own video, posted April 2020 (Arabic)'}, src=['un2020', 'ytabuanas', 'wsj2020'],
    text='Abdul Rahim al-Huwaiti, 43, a government employee, won’t let the land registry value his home. He films and posts online: “This is my home and I will protect it.” They will kill me, he says, and plant weapons.')
E['killed'].update(video={'yt': 'f8Mp_CKbjdE', 'label': 'His last videos, as the BBC showed them'}, src=['un2020', 'bbc2020', 'ytgreen', 'ytbbcarabic'],
    text='At about 5:40 a.m. dozens of Special Forces with armored trucks surround his house and open fire. He is killed in his home. It is the day after he refused the land registry.')
E['official'].update(video={'yt': 'vqJ_gVUJ3zM', 'label': 'Saudi state TV reads the official statement'}, src=['un2020', 'ytekhbariya', 'alqst2022'],
    text='State Security says he barricaded himself in, shot first, and kept weapons. No inquiry is known. His body is held for a week. Tribe members are offered 100,000 riyals each to disown him in public, ALQST reports.')
E['lethal'].update(src=['bbc2024'], text='The order to clear al-Khuraybah allowed lethal force: “whoever continues to resist should be killed”, a former intelligence colonel, Rabih Alenezi, later told the BBC. He says he faked illness to avoid it. The BBC could not verify this.')
E['maqna'].update(evictions=['maqna'], relocate=[['maqna', 'haql'], ['maqna', 'tabuk']], src=['un2023', 'alqst2023report'])
E['maqna'].pop('moves', None)
E['death'].update(src=['un2023', 'alqst2022'], text='The terrorism court in Riyadh sentences Shadly, Ibrahim and Atallah al-Huwaiti to death; ALQST dates it 2 October. Abdelnasser gets 27 years, Mahmoud 35. Their crime, the UN was told: speaking out against the evictions.')
E['appeal'].update(court='appealcourt', src=['un2023', 'alqst2023upheld'], title='Appeal rejected',
    text='The Specialized Criminal Court of Appeal in Riyadh upholds the three death sentences. One court is left: the Supreme Court. If it agrees, they can be executed at any time.')
E['last'].update(evictions=['khuraybah'], view='khuraybah', text='The last 15 or so houses of al-Khuraybah are torn down. One family stays: Abdul Rahim al-Huwaiti’s mother and sister, while his brothers are in prison.')
E['gone1'].update(view='gayal', text='Satellite pictures show empty plots where houses stood. Red shapes are buildings gone from the pictures. More than half of Gayal is gone.')
E['gone2'].update(view='sharma')
E['dig'].update(text='Earthworks begin. A trench is cut along the line, eventually about 120 km long, the Wall Street Journal reports. The deepest cut, at the western end by the Gulf of Aqaba, is about 20 km.', src=['linewiki', 'wsj2026vision', 'measured'])
E['stop'].update(text='The fund suspends work on The Line, reports say. The 170 km city has none of its towers. What exists is the trench.')

new = [
    {'id': 'plan', 'date': '2019-07-25', 'shown': 'July 2019', 'chapter': 'The land', 'view': 'region', 'kind': 'press',
     'title': 'The plan: move them out', 'threats': V,
     'text': 'Planning documents by U.S. consultants, seen by the Wall Street Journal, say the government will forcibly relocate more than 20,000 people. One Boston Consulting Group plan gives until 2025.', 'src': ['wsj2019']},
    {'id': 'heard', 'date': '2020-04-23', 'shown': 'April 2020', 'chapter': 'Eviction', 'view': 'europe', 'kind': 'press',
     'title': 'The world hears', 'text': 'The Wall Street Journal and the BBC report the killing. In London, Alya al-Huwaiti, who shared his videos, says she was threatened with Khashoggi’s fate. Eight of his cousins have been arrested, she says.',
     'src': ['wsj2020', 'bbc2020'], 'mark': 'london'},
    {'id': 'firms2020', 'date': '2020-06-02', 'shown': 'June 2020', 'chapter': 'Eviction', 'view': 'globe', 'kind': 'ngo',
     'title': 'Consultants asked to speak', 'text': 'Rights groups led by ALQST write to Boston Consulting Group, McKinsey and Oliver Wyman, NEOM’s consultants: condemn the abuses, or step back. None is known to have done so.', 'src': ['alqstletter2020']},
    {'id': 'two', 'date': '2023-02-16', 'shown': 'February 2023', 'chapter': 'Sentences', 'view': 'kingdom', 'kind': 'ngo',
     'title': 'Two more death sentences', 'text': 'Suleiman and Eid al-Huwaiti have also been sentenced to death, by a military court, after disappearing in custody, ALQST reports. Five Howeitat men now face execution.',
     'src': ['alqst2023report'], 'deaths': 2},
    {'id': 'reality', 'date': '2024-05-07', 'shown': 'May 2024', 'chapter': 'For nothing', 'view': 'line', 'kind': 'press',
     'title': 'A reality check', 'text': 'Only 2.4 km of the 170 km city is now expected by 2030, with fewer than 200,000 residents at first. The first 1.5 miles alone is estimated at over $100 billion.', 'src': ['wsj2024check', 'bbc2024']},
    {'id': 'colonel', 'date': '2024-05-09', 'shown': 'May 2024', 'chapter': 'For nothing', 'view': 'europe', 'kind': 'press',
     'title': 'The colonel who said no', 'text': 'Col. Rabih Alenezi, now in exile in Britain, tells the BBC he was ordered to clear al-Khuraybah with lethal force and refused. ALQST counts 47 villagers detained; 40 still held, 5 on death row.',
     'src': ['bbc2024'], 'mark': 'london'},
    {'id': 'ceo', 'date': '2024-11-12', 'shown': 'November 2024', 'chapter': 'For nothing', 'view': 'line', 'kind': 'press',
     'title': 'The boss leaves', 'text': 'NEOM’s chief executive leaves abruptly. 100,000 workers live in camps; the dig for The Line and its train is a gash over 60 miles long.', 'src': ['wsj2024ceo']},
    {'id': 'workers', 'date': '2024-12-28', 'shown': 'December 2024', 'chapter': 'For nothing', 'view': 'line', 'kind': 'press',
     'title': 'Builders die too', 'text': 'Gray crosses: people who died building NEOM, as reported. An AECOM executive drowned; a McKinsey consultant died in a head-on crash; NEOM listed eight workplace deaths in 2023. Places are approximate.', 'src': ['wsj2024hazard', 'alqst2024']},
    {'id': 'wrong', 'date': '2025-03-09', 'shown': 'March 2025', 'chapter': 'For nothing', 'view': 'region', 'kind': 'press',
     'title': 'Over $50 billion spent', 'text': 'More than $50 billion is spent, and a draft board paper puts the full cost by 2080 at $8.8 trillion: over 25 years of Saudi budgets.', 'src': ['wsj2025wrong']},
    {'id': 'freed', 'date': '2025-06-01', 'shown': 'By June 2025', 'chapter': 'For nothing', 'view': 'kingdom', 'kind': 'ngo',
     'title': 'One man out', 'text': 'Abdullah al-Huwaiti, given 50 years, is released, with other Howeitat prisoners, ALQST reports. Where he was held at the end is not published. The death sentences stand.', 'src': ['alqst2025'], 'released': ['abdullah']},
    {'id': 'mother', 'date': '2025-06-16', 'shown': '16 June 2025', 'chapter': 'For nothing', 'view': 'khuraybah', 'kind': 'ngo',
     'title': 'The last house', 'text': 'At night, with the local governor present, security forces raid Abdul Rahim’s house, the last one standing, and force out his mother and sister at gunpoint. al-Khuraybah is empty.',
     'src': ['alqst2025', 'ytfamily'], 'evictions': ['khuraybah'], 'video': {'yt': 'FiYjBey14Sc', 'label': 'The family’s story (Arabic, Dec 2026)'}},
    {'id': 'tunnels', 'date': '2025-12-29', 'shown': 'December 2025', 'chapter': 'For nothing', 'view': 'line',
     'title': 'Tunnels cancelled', 'text': 'NEOM ends the contract for a 12.5 km rail tunnel under The Line, held by Hyundai, Samsung and Archirodon. The second tunnel contract, with FCC and China State Construction, is cancelled too, and so is Webuild’s high-speed line to Oxagon.',
     'src': ['zawya2026', 'meed2026', 'railpro2026'], 'tunnels': True},
    {'id': 'ski', 'date': '2026-03-26', 'shown': 'March 2026', 'chapter': 'For nothing', 'view': 'region', 'kind': 'press',
     'title': 'No skiing either', 'text': 'Contracts are cancelled at Trojena, the $38 billion ski resort in the mountains, including a $5 billion dam 30% built.', 'src': ['wsj2026ski', 'wsj2026vision']},
    {'id': 'sand', 'date': '2026-04-05', 'shown': 'April 2026', 'chapter': 'For nothing', 'view': 'trench', 'kind': 'press',
     'title': 'Sand fills the trench', 'text': 'Wind is slowly blowing sand into a 75-mile trench meant to hold a bullet train. Worker camps are turning into ghost towns.', 'src': ['wsj2026vision']},
    {'id': 'axe', 'date': '2026-11-09', 'shown': 'November 2026', 'chapter': 'For nothing', 'view': 'kingdom',
     'title': 'Where they could die', 'text': 'Saudi Arabia executes by sword. In 2026 it announced executions in Tabuk, Mecca and the Eastern Province. If the Supreme Court agrees, the likeliest place is Tabuk region, home to the men: our guess. None of 2026’s executions were NEOM cases, ALQST says.',
     'src': ['cpwiki', 'okaz2026', 'khaleej2026', 'deerawiki', 'alqstemail'], 'likely': 'xtabuk'},
]

# --- Deaths of people building NEOM. No exact places are published: each
# is shown near the kind of place it happened, and says so. -------------
d['deaths'] = [
    {'date': '2021-06-01', 'shown': '2021', 'lat': 28.012, 'lon': 35.215, 'who': 'AECOM’s top executive in Saudi Arabia',
     'how': 'Drowned at a NEOM beach trying to rescue someone. NEOM banned scuba diving for a while after.', 'src': 'wsj2024hazard'},
    {'date': '2022-09-15', 'shown': 'September 2022', 'lat': 28.10, 'lon': 35.45, 'who': 'Three NEOM workers', 'n': 3,
     'how': 'Drove off an unfinished highway, an internal NEOM report says.', 'src': 'wsj2024hazard'},
    {'date': '2023-03-01', 'shown': '2023', 'lat': 28.20, 'lon': 35.85, 'who': 'A McKinsey consultant',
     'how': 'Killed in a head-on crash at night, after safety staff had warned NEOM about late driving on the region’s roads.', 'src': 'wsj2024hazard'},
    {'date': '2023-07-01', 'shown': '2023', 'lat': 28.125, 'lon': 34.93, 'who': 'Workers on NEOM sites', 'n': 3,
     'how': 'A falling pipe killed one; a wall fell on another; one died handling explosives. NEOM listed eight workplace deaths in 2023.', 'src': 'wsj2024bosses'},
    {'date': '2023-12-28', 'shown': '28 Dec 2023', 'lat': 28.135, 'lon': 35.00, 'who': 'Abdul Wali Skandar Khan, 25, civil engineer from Pakistan',
     'how': 'Killed when a guardrail collapsed on a NEOM site. His family is still seeking compensation.', 'src': 'alqst2024'},
    {'date': '2024-11-15', 'shown': 'November 2024', 'lat': 28.06, 'lon': 35.60, 'who': 'Five people', 'n': 5,
     'how': 'Five deaths at work and on the roads in one week, NEOM staff told the Journal.', 'src': 'wsj2024hazard'},
]

d['events'] = sorted(list(E.values()) + new, key=lambda e: e['date'])
E['end'].update(text='Three villages erased. One man shot dead at home. Five men on death row; no execution has been reported. A trench in the desert, for archaeologists to puzzle over centuries from now.', src=['un2023', 'alqst2025', 'wsj2026vision', 'semafor2026'])

P.write_text(json.dumps(d, indent=1, ensure_ascii=False) + '\n')
print(len(d['events']), 'events')
