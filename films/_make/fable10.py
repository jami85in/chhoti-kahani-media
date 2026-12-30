import json
style="Wide 16:9 landscape video, 8 seconds, stylised 3D animated family film look, warm colourful lighting. "
end=" No people. Natural ambient sounds only, no speech, no narration, no music, no text, no subtitles, no logo, no watermark."
F="a cute cartoon orange-red fox with big round expressive eyes, a fluffy white chest, a white tail tip and black legs"
Q="a tiny brown Indian palm squirrel with three pale stripes on its back and a bushy tail"
T="a tall wooden vine trellis in a green Indian vineyard"
G="one big bunch of purple grapes hanging very high from the trellis, far above her reach"
C=lambda s:s[0].upper()+s[1:]
N,X,S="narrator","fox","squirrel"
A=[
([(N,"अंगूरों के एक हरे-भरे बाग़ के पास, एक लोमड़ी रहती थी।")],f"Bright morning: {F} stands on a small grassy hill and looks out over the long green rows of an Indian vineyard. The camera slowly moves closer."),
([(X,"इस पूरे जंगल में मुझसे चालाक कोई नहीं!")],f"Close shot on a small grassy hill in bright morning light: {F} lifts her chin, puffs out her white chest and smiles proudly."),
([(N,"पर उस दिन, सुबह से उसे खाने को कुछ नहीं मिला था।")],f"Hot midday sun: {F} walks slowly along a dusty path beside a green Indian vineyard, head low, tired and hungry."),
([(X,"हाय! पेट में चूहे दौड़ रहे हैं!")],f"Close shot on a dusty vineyard path in hot midday sun: {F} sits down, looks at her own belly with drooping ears and a sad hungry face."),
([(N,"तभी हवा के साथ एक मीठी ख़ुशबू आई।")],f"Close shot beside a green vineyard in midday sun: {F} suddenly lifts her nose, sniffs the air, and her eyes open wide with joy."),
([(N,"ऊँची बेल पर, पके हुए अंगूरों का बड़ा-सा गुच्छा लटक रहा था।")],f"Low angle in bright midday sun: one big bunch of ripe purple grapes hangs very high from {T}, gently swinging, sunlight shining through the leaves. No animals."),
([(X,"वाह! आज तो दावत होगी!")],f"In bright midday sun {F} stands on the ground under {T}, looks up and licks her lips; {G}."),
([(N,"लोमड़ी ने पूरी ताक़त से छलाँग लगाई... पर अंगूर बहुत ऊँचे थे।")],f"Wide side view in bright midday sun: {F} jumps up from the ground under {T} and lands back on the ground; {G}, she never touches them."),
([(N,"दूसरी बार वह दूर से दौड़कर आई, और फिसलकर धूल में जा गिरी।")],f"Wide side view in bright midday sun: {F} runs fast along a dusty vineyard path, slips and slides on her belly through a cloud of dust. No grapes."),
([(N,"तीसरी बार वह एक पत्थर पर चढ़ी।"),(X,"बस... थोड़ा-सा और!")],f"Side view in bright midday sun: {F} stands on her hind legs on top of a round grey rock under {T}, wobbling and stretching her front paws up; {G}, a wide empty gap between her paws and the grapes."),
([(N,"पत्थर लुढ़का, और लोमड़ी धम्म से नीचे!")],f"In bright midday sun {F} sits dazed on dusty ground in a green vineyard, legs spread, blinking and shaking her head, while a round grey rock slowly rolls away beside her. No grapes."),
([(N,"ऊपर बैठी एक नन्ही गिलहरी यह सब देख रही थी।")],f"Close shot in warm afternoon light: {Q} sits on top of a wooden vine trellis among green leaves, looks down and tilts its head curiously. No fox."),
([(S,"लोमड़ी दीदी, मैं ऊपर से तोड़ दूँ?")],f"Close shot in warm afternoon light: {Q} leans down from the wooden top of a vine trellis with a friendly smile and waves one little paw. No fox."),
([(X,"मुझे किसी की मदद नहीं चाहिए!")],f"Close shot in warm afternoon light in a green vineyard: {F} turns her head away with closed eyes and a proud, stubborn face, nose in the air."),
([(N,"वह फिर कूदी, और फिर कूदी। पर अंगूर हाथ नहीं आए।")],f"Front view in warm late afternoon light: {F} hops up and down on the ground under {T}, tired and panting; {G}, she never touches them."),
([(N,"अब वह थककर चूर थी। पर हार मानना उसे मंज़ूर नहीं था।")],f"Warm late afternoon light: {F} lies flat on her belly on the dusty ground under {T}, tongue out, looking up with only her eyes; {G}."),
([(X,"हुँह! ये अंगूर तो खट्टे हैं! मुझे चाहिए ही नहीं।")],f"Close shot in warm late afternoon light under a vine trellis: {F} sits up, makes a sulky, disgusted face, as if tasting something sour, and turns her head away."),
([(N,"और वह मुँह फुलाकर वहाँ से चल दी।")],f"Seen from behind in orange evening light: {F} walks away along a dusty path between two rows of green vines, nose in the air, tail swinging."),
([(N,"गिलहरी ने एक अंगूर चखा।"),(S,"अरे! ये तो शहद जैसे मीठे हैं!")],f"Close shot in orange evening light: {Q} sits on top of a wooden vine trellis among green leaves, holds one purple grape in both paws, nibbles it and beams with delight. No fox."),
([(N,"लोमड़ी ने सुन लिया। पर वह पीछे नहीं मुड़ी।")],f"Front view in orange evening light: {F} walks towards the camera on a dusty vineyard path, one ear turns back to listen, her proud face slowly becomes sad."),
([(N,"उस रात भूखे पेट, उसे नींद नहीं आई।")],f"Blue moonlit night: {F} lies curled up in a small earthen den under tree roots, awake, looking out at the full moon."),
([(X,"शायद... वे मीठे ही थे।")],f"Close shot in blue moonlight inside a small earthen den: {F} rests her chin on her front paws, sighs softly and lowers her eyes."),
([(N,"सुबह वह लौट आई।"),(X,"गिलहरी बहन... मेरी मदद करोगी?")],f"Soft pink dawn light: {F} stands on the ground under {T}, looks up shyly with a small smile and lowered ears. A tiny brown squirrel sits on top of the trellis and looks down at her."),
([(N,"सीख: जो चीज़ न मिले, उसे बुरा कहना आसान है। मदद माँगना समझदारी है।")],f"Golden sunrise: {F} and {Q} sit side by side on green grass in front of a vineyard, a bunch of purple grapes on the grass between them, both smiling. The camera slowly moves back."),
]
ch={1:"भूखी लोमड़ी",6:"ऊँचे अंगूर",12:"गिलहरी की बात",17:"अंगूर खट्टे हैं!",21:"रात और सुबह"}
sc=[]
for i,(l,p) in enumerate(A,1):
    s={"id":i}
    if i in ch: s["chapter"]=ch[i]
    s["lines"]=[{"who":w,"say":t} for w,t in l]; s["prompt"]=style+C(p)+end; sc.append(s)
d={"slug":"fable10","kind":"film","format":"landscape","title":"लोमड़ी और खट्टे अंगूर","out":"Lomdi_aur_Angoor_Full",
"source":"Aesop, Perry 15 (public domain). Own Hindi retelling; the squirrel, the night and the morning are our additions.",
"voices":{"narrator":{"voice":"hi-IN-MadhurNeural","rate":"+0%","pitch":"+0Hz"},"fox":{"voice":"hi-IN-SwaraNeural","rate":"+2%","pitch":"+4Hz"},"squirrel":{"voice":"hi-IN-SwaraNeural","rate":"+8%","pitch":"+45Hz"}},
"hook":{"who":"narrator","say":"मीठे अंगूर सामने थे... फिर लोमड़ी ने उन्हें खट्टा क्यों कहा?","scene":10},"scenes":sc}
json.dump(d,open("films/fable10/story.json","w"),ensure_ascii=False,indent=1)
print(len(sc),"scenes",sum(len(x["say"].split()) for s in sc for x in s["lines"]),"words")
