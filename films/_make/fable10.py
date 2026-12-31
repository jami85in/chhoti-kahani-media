# story.json was edited by hand after this script (31 Dec). Do not re-run.
import json
style="Wide 16:9 landscape video, 8 seconds, stylised 3D animated family film look, warm colourful lighting. "
end=" No people. Natural ambient sounds only, no speech, no narration, no music, no text, no subtitles, no logo, no watermark."
F="a cute cartoon orange-red fox with big round amber eyes, a small slim body, natural four-legged fox shape, a fluffy white chest, a white tail tip and black legs"
Q="a tiny brown Indian palm squirrel with three pale stripes on its back and a bushy tail"
T="a very tall vine trellis, towering to four times her height, made of two brown wooden posts and one top beam in a green Indian vineyard"
G="one bunch of purple grapes hangs at the very top edge of the frame, with wide empty sky between her and the grapes"
C=lambda s:s[0].upper()+s[1:]
N,X,S="narrator","fox","squirrel"
A=[
([(N,"अंगूरों के एक हरे-भरे बाग़ के पास, एक लोमड़ी रहती थी।")],f"Bright morning: {F} stands on a small grassy hill and looks out over the long green rows of an Indian vineyard. The camera slowly moves closer."),
([(X,"मैं जो चाहूँ, वह पाकर ही रहती हूँ!")],f"Close shot on a small grassy hill in bright morning light: {F} lifts her chin, puffs out her white chest and smiles proudly."),
([(N,"पर सुबह से खाने को कुछ नहीं मिला था, और पेट में चूहे दौड़ रहे थे।")],f"Hot midday sun: {F} walks slowly along a dusty path beside a green Indian vineyard, head low, tired and hungry."),
([(N,"तभी हवा के साथ एक मीठी ख़ुशबू आई।")],f"Close shot beside a green vineyard in midday sun: {F} sniffs the air with her nose raised and eyes wide with joy."),
([(N,"ऊँची बेल पर, पके हुए अंगूरों का बड़ा-सा गुच्छा लटक रहा था।")],f"Low angle in bright midday sun: one big bunch of ripe purple grapes hangs very high from the top beam of a very tall wooden vine trellis in a green Indian vineyard, gently swinging, sunlight shining through the leaves."),
([(X,"वाह! आज तो दावत होगी!")],f"In bright midday sun {F} stands on the ground under {T}, looks up and licks her lips; {G}."),
([(N,"लोमड़ी ने पूरी ताक़त से छलाँग लगाई... पर अंगूर बहुत ऊँचे थे।")],f"Wide side view in bright midday sun: {F} leaps once below {T}, the fox stays small in the lower third of the frame; {G}."),
([(N,"दूसरी बार वह दूर से दौड़कर आई, और फिसलकर धूल में जा गिरी।")],f"Low front view in bright midday sun: {F} slides on her belly along a dusty vineyard path in a cloud of dust."),
([(N,"तीसरी बार वह एक पत्थर पर चढ़ी।"),(X,"बस... थोड़ा-सा और!")],f"Wide side view in bright midday sun: {F} stands on her hind legs on top of a round grey rock below {T}, wobbling, her front paws reaching only halfway up the posts; the fox stays small in the lower third of the frame; {G}."),
([(N,"पत्थर लुढ़का, और लोमड़ी धड़ाम से नीचे आ गिरी!")],f"In bright midday sun {F} sits dazed on dusty ground in a green vineyard, legs spread, while a round grey rock slowly rolls away beside her."),
([(N,"ऊपर बैठी एक नन्ही गिलहरी यह सब देख रही थी।")],f"Low wide shot looking up from the ground in warm afternoon light: {Q} sits on the top beam of a very tall wooden vine trellis among green leaves, looks down and tilts its head curiously."),
([(S,"लोमड़ी दीदी, मैं अंगूर नीचे गिरा दूँ?")],f"Close shot in warm afternoon light: {Q} leans down from the wooden top beam of a vine trellis with a friendly smile and waves one little paw."),
([(X,"मुझे किसी की मदद नहीं चाहिए!")],f"Close shot in warm afternoon light in a green vineyard: {F} turns her head away with closed eyes and a proud, stubborn face, nose in the air."),
([(N,"वह बार-बार कूदी, और थककर चूर हो गई। पर गिलहरी के सामने हार कैसे माने?")],f"Warm late afternoon light, seen from high above: {F} lies flat on her belly on bare dusty ground, tongue out, exhausted, breathing hard."),
([(X,"रहने दो! ये अंगूर तो खट्टे हैं! मुझे चाहिए ही नहीं।")],f"Close shot in warm late afternoon light in front of green vine leaves: {F} sits with her mouth closed, wrinkling her nose in a sulky, disgusted face."),
([(N,"वह मुँह फुलाकर चल दी। पर बात यहीं ख़त्म नहीं हुई।")],f"Seen from behind in orange evening light: {F} walks away along a dusty path between two rows of green vines, nose in the air, tail swinging."),
([(N,"गिलहरी ने एक अंगूर चखा।"),(S,"अरे! ये तो शहद जैसे मीठे हैं!")],f"Close shot in orange evening light: {Q} sits on the wooden top beam of a vine trellis among green leaves, holds one purple grape in both paws, nibbles it and beams with delight."),
([(N,"लोमड़ी ने सुन लिया। पर वह पीछे नहीं मुड़ी।")],f"Front view in orange evening light: {F} walks slowly towards the camera on a dusty vineyard path, one ear turned backwards, eyes sad."),
([(N,"उस रात उसे नींद नहीं आई।"),(X,"शायद... वो अंगूर मीठे ही थे।")],f"Cool blue moonlight: {F} lies curled up awake in a small earthen den under tree roots, chin on her front paws, eyes open and sad, a full moon outside."),
([(N,"सुबह वह लौट आई।"),(X,"गिलहरी बहन... मैंने झूठ बोला था। मदद करोगी?")],f"Soft pink dawn light: {F} stands on the ground below {T}, looks up shyly with a small smile and lowered ears. {C(Q)} sits on the top beam and looks down at her."),
([(N,"गिलहरी ने गुच्छा नीचे गिरा दिया।"),(X,"सच में... कितने मीठे हैं!")],f"Close shot in soft pink dawn light on green grass: {F} chews happily with closed eyes and a blissful smile, a big bunch of purple grapes lying on the grass in front of her paws, {Q}, only as tall as the fox's front leg, sitting beside the grapes and watching her."),
([(N,"सीख: जो चीज़ हाथ न आए, उसे खट्टा कह देने से सच नहीं बदलता।")],f"Golden sunrise: {F} and {Q} sit side by side on green grass in front of a vineyard, the squirrel only as tall as the fox's front leg, a bunch of purple grapes on the grass between them, both smiling. The camera slowly moves back."),
]
ch={1:"भूखी लोमड़ी",5:"ऊँचे अंगूर",11:"गिलहरी की बात",15:"अंगूर खट्टे हैं!",19:"रात और सुबह"}
sc=[]
for i,(l,p) in enumerate(A,1):
    s={"id":i}
    if i in ch: s["chapter"]=ch[i]
    s["lines"]=[{"who":w,"say":t} for w,t in l]; s["prompt"]=(style.replace("warm colourful lighting","cool blue moonlight") if "moonlight" in p else style)+C(p)+end; sc.append(s)
d={"slug":"fable10","kind":"film","format":"landscape","title":"लोमड़ी और खट्टे अंगूर","out":"Lomdi_aur_Angoor_Full",
"source":"Aesop, Perry 15 (public domain). Own Hindi retelling; the squirrel, the night and the morning are our additions.",
"voices":{"narrator":{"voice":"hi-IN-MadhurNeural","rate":"+0%","pitch":"+0Hz"},"fox":{"voice":"hi-IN-SwaraNeural","rate":"+2%","pitch":"+4Hz"},"squirrel":{"voice":"hi-IN-SwaraNeural","rate":"+8%","pitch":"+45Hz"}},
"hook":{"who":"narrator","say":"लोमड़ी ने अंगूर चखे ही नहीं... फिर उन्हें खट्टा क्यों कहा?","scene":15},"scenes":sc}
json.dump(d,open("films/fable10/story.json","w"),ensure_ascii=False,indent=1)
print(len(sc),"scenes",sum(len(x["say"].split()) for s in sc for x in s["lines"]),"words")
