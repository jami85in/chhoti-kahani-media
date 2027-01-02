"""Writes story.json and shots_v2.json of the realistic film fable5 (the lion and the mouse). Edit here, then run."""
import json
from pathlib import Path
P = Path(__file__).parent
N, L, M = "narrator", "lion", "mouse"
S = [(1, "नींद में शेर", [(N, "भरी दोपहर थी। जंगल का सबसे ताक़तवर शेर... गहरी नींद में था।")]),
 (2, None, [(N, "और वहीं सूखे पत्तों में, एक नन्हा चूहा दाने ढूँढ रहा था।")]),
 (3, None, [(M, "बस, उस टीले के ऊपर से निकल जाऊँ... और घर!")]),
 (4, None, [(N, "वह चढ़ तो गया। पर यह टीला गरम था... और साँस ले रहा था!")]),
 (5, None, [(N, "दो सुनहरी आँखें खुलीं।")]),
 (6, "एक वादा", [(N, "चूहा भागता, उससे पहले ही एक भारी पंजा उसके सामने आ गिरा।")]),
 (7, None, [(M, "मुझे जाने दीजिए, महाराज! एक दिन मैं आपके काम आऊँगा।")]),
 (8, None, [(L, "तू? मेरे काम आएगा?"), (N, "शेर को इतनी हँसी आई कि उसका ग़ुस्सा ही उतर गया।")]),
 (9, None, [(L, "जा, भाग जा।")]),
 (10, None, [(N, "चूहा पत्तों में ग़ायब हो गया। शेर यह बात भूल गया... चूहा नहीं भूला।")]),
 (11, "जाल", [(N, "कई दिन बाद, एक शाम, शेर का पैर एक रस्सी पर पड़ा।")]),
 (12, None, [(N, "ऊपर से भारी जाल गिरा। वह जितना ज़ोर लगाता, जाल उतना ही कसता।")]),
 (13, None, [(N, "उसकी दहाड़ दूर तक गई। हिरन भाग गए, पक्षी उड़ गए। पास कोई नहीं आया।")]),
 (14, None, [(N, "सिर्फ़ एक ने सुना... और वह उसी ओर दौड़ पड़ा।")]),
 (15, "नन्हे दाँत", [(M, "हिलिए मत, महाराज। अब मेरी बारी है।")]),
 (16, None, [(N, "नन्हे दाँत चलने लगे। एक रस्सी कटी... फिर दूसरी... फिर तीसरी।")]),
 (17, None, [(N, "और चाँद निकलते-निकलते, पूरा जाल ढीला पड़ गया।")]),
 (18, None, [(L, "उस दिन मैं तुझ पर हँसा था।"), (M, "जी महाराज। पर छोड़ा भी तो आपने ही था।")]),
 (19, None, [(N, "ताक़त ने चूहे को छोड़ा था। और उसी छोटी-सी दया ने, शेर को बचा लिया।")])]
story = {"slug": "fable5", "kind": "film", "format": "landscape", "title": "शेर और चूहा", "out": "Sher_aur_Chuha_Full",
 "source": "Aesop, Perry 150 (public domain); also told in Indian schools. Own Hindi retelling.",
 "voices": {N: {"voice": "hi-IN-MadhurNeural", "rate": "-3%", "pitch": "+0Hz"}, L: {"voice": "hi-IN-MadhurNeural", "rate": "-10%", "pitch": "-22Hz"}, M: {"voice": "hi-IN-SwaraNeural", "rate": "+6%", "pitch": "+38Hz"}},
 "hook": {"who": N, "say": "जिस चूहे पर शेर हँसा था... आज उसकी जान उसी चूहे के दाँतों में थी!", "scene": 16},
 "scenes": [dict({"id": i, "lines": [{"who": w, "say": t} for w, t in ls]}, **({"chapter": c} if c else {})) for i, c, ls in S]}
json.dump(story, open(P / "story.json", "w"), ensure_ascii=False, indent=1)
H = "Wide 16:9 landscape video, 8 seconds. Photorealistic live-action wildlife film, {n}, filmed on a 35mm cinema camera, shallow depth of field, lifelike fur texture, natural animal movement, fine film grain, muted earthy colours of forest green, brown earth and pale gold. "
T = " No people. Natural ambient sounds only, no speech, no narration, no music, no text, no subtitles, no logo, no watermark."
F = "In an open dry teak forest with tall straight trunks, brown fallen leaves and patches of green undergrowth, "
LI = "the same lion as in <Image 1>, a real male Asiatic lion with tawny sandy fur, a short dark-brown and golden mana that leaves the ears visible, a broad smooth nose and amber eyes".replace("mana", "mane")
MO = "a real tiny Indian field mouse with warm brown fur, a cream-white belly, big round ears, shiny black eyes, long whiskers and a thin tail"
MM = "the same mouse as in <Image {k}>, " + MO
NET = "one thick brown jute rope net with big square openings"
day, eve, moon = "warm sunny midday light with soft patches of sun, ", "low golden evening light, ", "soft blue moonlight, "
U = " Use the reference images only for the animals' look, not their background."
UN = " Use the reference images only for the animals' and the net's look, not their background."
one, two, mm = "one real animal", "two real animals", "one real tiny animal"
I = []
def a(id, sc, n, t, refs=(), size="mid"): I.append({"id": id, "scene": sc, "size": size, "ori": "landscape", "prompt": H.format(n=n) + t + T, **({"refs": [{"id": r, "t": s} for r, s in refs]} if refs else {})})
LR, MR, NR = ("K1_lion3", 2), ("M5_mouse", 2), ("M5_net", 2)
a("M5_mouse", 2, mm, f"Close side shot at the animal's eye level, camera still. {F}{day}{MO} sits on brown fallen leaves, body facing right, whole body in frame, then slowly turns its head towards the camera, whiskers moving. Only one mouse.")
a("M5_net", 12, "one object", f"High side shot, camera still. On a bare brown forest floor with a few dry leaves, {eve}{NET} lies spread flat on the ground, every rope clearly visible, thick, frayed and worn. The net does not move. No animals.")
a("M5_01", 1, one, f"Side shot at ground level, camera slowly moving closer. {F}{day}{LI}, lies fast asleep, chin resting on its front paws, eyes closed, head, mane and front paws fill the frame, its mane moves softly with each slow breath. Only one lion.{U}", [LR])
a("M5_02", 2, mm, f"Close shot at ground level, camera still. {F}{day}{MM.format(k=1)}, runs in short quick steps between brown fallen leaves, stops, holds one small seed in its front paws and nibbles it. Only one mouse.{U}", [MR])
a("M5_03", 3, mm, f"Shot at ground level from behind the mouse, camera still. {F}{day}{MM.format(k=1)}, stands on its hind legs in the foreground and looks up at a soft golden-brown furry mound, out of focus, that fills the background and rises and falls very slowly. Only one mouse.{U}", [MR])
a("M5_04", 4, two, f"Extreme close shot, camera still. {day.capitalize()}{MM.format(k=2)}, climbs over the thick dark-brown and golden mane of the sleeping lion of <Image 1>, pushes through the long hair and stops on top, ears up. Only the mane and the mouse are visible. Only one mouse.{U}", [LR, MR])
a("M5_05", 5, one, f"Extreme close front shot of the face, camera still. {day.capitalize()}{LI}, lies with its chin on the ground, eyes closed; then both amber eyes open slowly and look straight up. Only one lion.{U}", [LR], "face")
a("M5_06", 6, two, f"Low shot at ground level, camera still. {F}{day}one huge tawny lion paw comes down softly on the leaves on the left, leaves fly up, and stops a hand's width in front of {MM.format(k=1)}, which sits on the right, frozen, and looks up at it. Only the front paw and leg of the lion are in the picture. The mouse is not touched. One paw and one mouse only.{U}", [MR])
a("M5_07", 7, two, f"Low side shot at ground level, camera still. {F}{day}on the left the big head of {LI}, lying with its chin low on the leaves, mouth closed, facing right. On the right {MM.format(k=2)}, sits upright on its hind legs facing left, its two front paws held together at its chest, and looks up at the lion. A clear gap stays between them. Only the head, mane and front paws of the lion are in the picture. One lion and one mouse only.{U}", [LR, MR])
a("M5_08", 8, one, f"Close shot from slightly below, camera still. {F}{day}{LI}, head and mane only, throws its head back, opens its mouth wide and closes it again, shaking its mane, as if laughing, eyes half closed, relaxed. Only one lion.{U}", [LR], "face")
a("M5_09", 9, one, f"Close side shot, camera still. {F}{day}{LI}, head, mane and front paws only, lying down, lifts one front paw slowly aside, lowers its head on its paws again and closes its eyes. Only one lion.{U}", [LR])
a("M5_10", 10, mm, f"Low shot at ground level, camera still. {F}{day}{MM.format(k=1)}, runs away from the camera over brown leaves, stops once on a small root, looks back over its shoulder, then slips under the leaves and is gone. Only one mouse.{U}", [MR])
a("M5_11", 11, one, f"Extreme close shot at ground level, camera still. {F}{eve}the two front paws of a tawny lion walk slowly through dry leaves from left to right; one paw presses down on a thick brown rope half hidden under the leaves, and the rope jerks tight. Only the front paws and lower front legs are in the picture. Only one lion.")
a("M5_12", 12, one, f"Front shot at eye level, camera still. On open bare ground with no trees near, {eve}{LI}, lies on its belly facing the camera under {NET} as in <Image 2>, which lies over its head, mane, shoulders and back like a heavy blanket; it pushes its head and front paws against the ropes, and the net holds. Its eyes are wide and tired. Only the front of the lion is visible. Only one lion, no injury.{UN}", [LR, NR])
a("M5_13", 13, one, f"Close front shot of the head, camera still. On open bare ground, {eve}{LI}, under the thick brown ropes of the net of <Image 2>, lifts its head and roars loudly with its mouth wide open, ropes pressed into its mane. Only one lion, no injury.{UN}", [LR, NR], "face")
a("M5_13b", 13, "real birds and deer", f"Wide shot, camera still. {F}{eve}a small herd of spotted deer lifts their heads at the same moment and runs away to the right, while a flock of dark birds bursts out of the tree tops.")
a("M5_14", 14, mm, f"Close shot at ground level, camera moving along beside it. {F}{eve}{MM.format(k=1)}, runs very fast from left to right over leaves and roots, ears back, tail stretched out. Only one mouse.{U}", [MR])
a("M5_15", 15, two, f"Low side shot at ground level, camera still. On open bare ground, {eve}on the left the head of {LI}, lying flat on the ground under the thick brown ropes of a jute net, mouth closed, looking tired. On the right, outside the net, {MM.format(k=2)}, stands upright on its hind legs facing left and puts one front paw on a rope. Only the head and mane of the lion are in the picture. One lion and one mouse only.{U}", [LR, MR])
a("M5_16", 16, mm, f"Extreme close side shot, camera still. {eve.capitalize()}{MM.format(k=1)}, holds one thick brown jute rope with both front paws and gnaws at it with quick small bites; single fibres snap one after another, and the rope gets thinner and thinner and breaks in two. Soft tawny fur, out of focus, behind it. Only one mouse.{U}", [MR], "face")
a("M5_16b", 16, "one object", f"Extreme close shot, camera still. {eve.capitalize()}one thick brown jute rope of a net is stretched tight across the picture against blurred tawny fur; its fibres are chewed almost through, the last fibres snap one by one, and the two ends spring apart. No animals' faces.")
a("M5_17", 17, one, f"Front shot at eye level, camera still. On open bare ground at night, {moon}a big full moon low behind it, {LI}, head, mane and front legs, rises slowly to its feet, and the loose brown rope net slides off its mane and shoulders down to the ground. Only the front of the lion is visible. Only one lion.{U}", [LR])
a("M5_18", 18, two, f"Low side shot at ground level, camera still. On open bare ground at night, {moon}on the left the head of {LI}, lowers itself gently down to the ground, mouth closed, facing right, until its nose is close to {MM.format(k=2)}, which sits upright on the right facing left and looks up calmly. Both stay still, breath visible. Only the head and mane of the lion are in the picture. One lion and one mouse only.{U}", [LR, MR])
a("M5_19", 19, two, f"Side shot, camera slowly moving back. {F}soft golden early-morning light, {LI}, lies relaxed with its head up, seen from the front, front paws stretched out, and {MM.format(k=2)}, sits on top of its front paw. Both look at the rising sun on the right. One lion and one mouse only.{U}", [LR, MR])
json.dump({"note": "fable5 (lion and mouse), realistic look. Lion = K1_lion3 of fable1. Masters M5_mouse, M5_net first. Lion only as head, mane, front.", "items": I}, open(P / "shots_v2.json", "w"), ensure_ascii=False, indent=1)
print(len(S), "scenes", len(I), "clips", sum(len(t.split()) for _, _, ls in S for _, t in ls), "words")
