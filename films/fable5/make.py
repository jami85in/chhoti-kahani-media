"""Writes story.json and shots_v2.json of the realistic film fable5 (the lion and the mouse). Edit here, then run."""
import json
from pathlib import Path
P = Path(__file__).parent
N, L, M = "narrator", "lion", "mouse"
S = [(1, "नींद में शेर", [(N, "भरी दोपहर थी। जंगल का सबसे ताक़तवर शेर... गहरी नींद में था।")]),
 (2, None, [(N, "और वहीं सूखे पत्तों में, एक नन्हा चूहा दाने ढूँढ रहा था।")]),
 (3, None, [(M, "बस, उस टीले के ऊपर से निकल जाऊँ... और घर!")]),
 (4, None, [(N, "वह चढ़ तो गया। पर यह टीला गरम था... और साँस ले रहा था!")]),
 (5, None, [(N, "दो सुनहरी आँखें खुलीं।"), (L, "किसने जगाया मुझे?")]),
 (6, "एक वादा", [(N, "चूहा कूदकर भागा ही था... कि एक भारी पंजा ठीक सामने आ गिरा!")]),
 (7, None, [(M, "मुझे जाने दीजिए, महाराज! एक दिन मैं आपके काम आऊँगा।")]),
 (8, None, [(L, "तू? मेरे काम आएगा?"), (N, "शेर को इतनी हँसी आई कि उसका ग़ुस्सा ही उतर गया।")]),
 (9, None, [(L, "जा, भाग जा। और हाँ... अगली बार देखकर चढ़ना!")]),
 (10, None, [(N, "चूहा पत्तों में ग़ायब हो गया। शेर यह बात भूल गया... चूहा नहीं भूला।")]),
 (11, "जाल", [(N, "कई दिन बाद, एक शाम, शेर का पैर शिकारियों के फंदे पर पड़ा।")]),
 (12, None, [(N, "पलक झपकते ही वह जाल में था। जितना ज़ोर लगाता, जाल उतना ही कसता।")]),
 (13, None, [(N, "उसकी दहाड़ दूर तक गई। हिरन भागे, पक्षी उड़ गए। और सुबह शिकारी आने वाले थे।")]),
 (14, None, [(N, "पर एक ने वह दहाड़ पहचान ली... और उसी ओर दौड़ पड़ा।")]),
 (15, "नन्हे दाँत", [(M, "हिलिए मत, महाराज। अब मेरी बारी है।")]),
 (16, None, [(N, "नन्हे दाँत चलने लगे। एक-एक रेशा टूटता गया... और चट! पहली रस्सी कट गई।")]),
 (17, None, [(N, "चाँद निकलते-निकलते आख़िरी रस्सी भी कट गई... और शेर आज़ाद था।")]),
 (18, None, [(L, "उस दिन मैं तुझ पर हँसा था।"), (M, "जी महाराज। पर छोड़ा भी तो आपने ही था।")]),
 (19, None, [(N, "शेर ने फिर किसी को छोटा नहीं समझा। और चूहा? उसे अपना टीला वापस मिल गया!")])]
story = {"slug": "fable5", "kind": "film", "format": "landscape", "title": "शेर और चूहा", "out": "Sher_aur_Chuha_Full",
 "source": "Aesop, Perry 150 (public domain); also told in Indian schools. Own Hindi retelling.",
 "voices": {N: {"voice": "hi-IN-MadhurNeural", "rate": "-3%", "pitch": "+0Hz"}, L: {"voice": "hi-IN-MadhurNeural", "rate": "-10%", "pitch": "-22Hz"}, M: {"voice": "hi-IN-SwaraNeural", "rate": "+6%", "pitch": "+38Hz"}},
 "hook": {"who": N, "say": "शेर जाल में था... और उसकी जान एक चूहे के हाथ में!", "scene": 15},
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
HO = H.replace("wildlife film", "film").replace("lifelike fur texture, natural animal movement", "lifelike rope texture")
def a(id, sc, n, t, refs=(), size="mid"): I.append({"id": id, "scene": sc, "size": size, "ori": "landscape", "prompt": (HO if n == "one object" else H).format(n=n) + t + T, **({"refs": [{"id": r, "t": s} for r, s in refs]} if refs else {})})
LR, LF, MR, NR = ("K1_lion3", 2), ("K1_lion", 5), ("M5_mouse", 2), ("M5_net", 2)
a("M5_mouse", 2, mm, f"Close side shot at the animal's eye level, camera still. {F}{day}{MO} sits on brown fallen leaves, body facing right, whole body in frame, then slowly turns its head towards the camera, whiskers moving. Only one mouse.")
a("M5_net", 12, "one object", f"High side shot, camera still. On a bare brown forest floor with a few dry leaves, {eve}{NET} lies spread flat on the ground, every rope clearly visible, thick, frayed and worn. The net does not move. No animals.")
a("M5_01", 1, one, f"Side shot at ground level, camera slowly moving closer. {F}{day}{LI}, lies fast asleep, chin resting on its front paws, eyes closed, head, mane and front paws fill the frame, its mane moves softly with each slow breath. Only one lion.{U}", [LR])
a("M5_02", 2, mm, f"Close shot at ground level, camera still. {F}{day}{MM.format(k=1)}, runs in short quick steps between brown fallen leaves, stops and pushes its nose under the leaves, searching for seeds. Only one mouse.{U}", [MR])
a("M5_03", 3, mm, f"Shot at ground level from behind the mouse, camera still. {F}{day}{MM.format(k=1)}, stands on its hind legs in the foreground and looks up at a soft golden-brown furry mound, out of focus, that fills the background and rises and falls very slowly. Only one mouse.{U}", [MR])
a("M5_04", 4, two, f"Extreme close shot, camera still. {day.capitalize()}{MM.format(k=1)}, climbs over the thick dark-brown and golden mane of a sleeping lion, pushes through the long hair and stops on top, ears up. Only the mane and the mouse are visible. Only one mouse.{U}", [MR])
a("M5_05", 5, one, f"Extreme close front shot of the face, camera still. {day.capitalize()}{LI}, lies with its chin on the ground, eyes closed; then both amber eyes open and look slowly to the left. Only one lion.{U}", [LF], "face")
a("M5_06", 6, two, f"Low shot at ground level, camera still. {F}{day}one huge tawny lion paw comes down softly on the leaves on the left, leaves fly up, and stops about twenty centimetres in front of {MM.format(k=1)}, which sits on the right, frozen, and looks up at it. Only the front paw and leg of the lion are in the picture. The mouse is not touched. One paw and one mouse only.{U}", [MR])
a("M5_07", 7, two, f"Low side shot at ground level, camera still. {F}{day}on the left the big head of {LI}, lying with its chin low on the leaves, mouth closed, facing right. On the right {MM.format(k=2)}, sits upright on its hind legs facing left, its two front paws held together at its chest, and looks up at the lion. A clear gap stays between them. Only the head, mane and front paws of the lion are in the picture. One lion and one mouse only.{U}", [LR, MR])
a("M5_08", 8, one, f"Close shot from slightly below, camera still. {F}{day}{LI}, head and mane only, opens its mouth wide once, as if laughing, eyes half closed, relaxed. Only one lion.{U}", [LF], "face")
a("M5_09", 9, one, f"Close side shot, camera still. {F}{day}{LI}, head, mane and front paws only, lying down, slowly slides one front paw aside. Only one lion.{U}", [LR])
a("M5_10", 10, mm, f"Low shot at ground level, camera still. {F}{day}{MM.format(k=1)}, runs away from the camera over brown leaves and disappears behind a pile of leaves. Only one mouse.{U}", [MR])
a("M5_11", 11, one, f"Extreme close shot at ground level, camera still. On open bare ground with scattered dry leaves and no trees near, {eve}the two front paws of a tawny lion walk slowly through dry leaves from left to right; one paw presses down on a thick brown rope half hidden under the leaves, and the rope jerks tight. Only the front paws and lower front legs are in the picture. Only one lion.")
a("M5_12", 12, one, f"Front shot at eye level, camera still. On open bare ground with no trees near, {eve}{LI}, lies on its belly facing the camera under {NET} as in <Image 2>, which lies over its head, mane, shoulders and back like a heavy blanket; it pushes its head and front paws against the ropes, and the net holds. Its eyes are tired. Only the front of the lion is visible. Only one lion, no injury.{UN}", [LR, NR])
a("M5_13", 13, one, f"Close front shot of the head, camera still. On open bare ground, {eve}{LI}, under the thick brown ropes of the net of <Image 2>, lifts its head and roars loudly with its mouth wide open, ropes resting on its mane, none across its face or mouth. Only one lion, no injury.{UN}", [LF, NR], "face")
a("M5_13b", 13, "real birds and deer", f"Wide shot, camera still. {F}{eve}a small herd of spotted deer lifts their heads at the same moment and runs away to the right.")
a("M5_13c", 13, "real birds", f"Wide shot looking up, camera still. {F}{eve}a flock of small dark birds bursts out of the tree tops and flies away to the right.")
a("M5_14", 14, mm, f"Close shot at ground level, camera moving along beside it. {F}{eve}{MM.format(k=1)}, runs very fast from left to right over leaves and roots, ears back, tail stretched out. Only one mouse.{U}", [MR])
a("M5_15", 15, two, f"Low side shot at ground level, camera still. On open bare ground, {eve}on the left the head of {LI}, lying on its belly with its chin on the ground and its eyes open, mouth closed, under the thick brown ropes of the net of <Image 3>. On the right, outside the net, {MM.format(k=2)}, stands upright on its hind legs facing left and puts one front paw on a rope. Only the head and mane of the lion are in the picture. One lion and one mouse only.{UN}", [LR, MR, NR])
a("M5_16", 16, mm, f"Extreme close side shot, camera still. {eve.capitalize()}{MM.format(k=1)}, holds one thick brown jute rope with both front paws and gnaws at it with quick small bites; single fibres snap. Soft tawny fur, out of focus, behind it. Only one mouse.{U}", [MR], "face")
a("M5_16b", 16, "one object", f"Extreme close shot, camera still. {eve.capitalize()}one thick brown jute rope of a net is stretched tight across the picture against blurred tawny fur; its fibres are chewed almost through, the last fibres snap one by one, and the two ends spring apart. No animals' faces.")
a("M5_17", 17, one, f"Front shot at eye level, camera still. On open bare ground at night, {moon}{LI}, stands facing the camera, the loose brown rope net of <Image 2> lying flat on the ground in front of its paws, and shakes its mane once. Only the head, mane and front legs of the lion are visible. Only one lion.{UN}", [LR, NR])
a("M5_18", 18, two, f"Low side shot at ground level, camera still. On open bare ground at night, {moon}on the left the head of {LI}, rests on the ground, mouth closed, facing right, its nose a short gap from {MM.format(k=2)}, which sits upright on the right facing left and looks up calmly. Both stay still. Only the head and mane of the lion are in the picture. One lion and one mouse only.{U}", [LR, MR])
a("M5_19", 19, two, f"Front shot, camera still. {F}soft golden early-morning light, {LI}, lies relaxed with its head up, front paws stretched out, eyes half closed, and {MM.format(k=2)}, sits on the thick mane on top of the lion's head, between the ears. One lion and one mouse only.{U}", [LR, MR])
json.dump({"note": "fable5 (lion and mouse), realistic look. Lion = K1_lion3 of fable1. Masters M5_mouse, M5_net first. Lion only as head, mane, front.", "items": I}, open(P / "shots_v2.json", "w"), ensure_ascii=False, indent=1)
print(len(S), "scenes", len(I), "clips", sum(len(t.split()) for _, _, ls in S for _, t in ls), "words")
