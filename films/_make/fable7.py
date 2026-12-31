# story.json was edited by hand after this script (31 Dec). Do not re-run.
import json
style="Wide 16:9 landscape video, 8 seconds, stylised 3D animated family film look, rich natural colours. "
end=" No people. Natural ambient sounds only, no speech, no narration, no music, no text, no subtitles, no logo, no watermark."
H="a lean sandy-brown cartoon hare with very long ears, big brown eyes, a white tail and a small red scarf around his neck"
K="a small cute 3D cartoon tortoise with a big round head, big round expressive black eyes, a friendly smile, smooth olive-green skin and a domed dark-brown shell"
B="a big old banyan tree"
KD=K.replace("a friendly smile, ","")
R="a narrow dirt path through bright green rolling hills after the monsoon"
C=lambda s:s[0].upper()+s[1:]
N,X,T,O="narrator","hare","tortoise","owl"
A=[
([(N,"यह खरगोश हवा से बातें करता था। और यह बात सबको बताता भी था।")],f"Wide tracking shot in clear morning light: {H} runs very fast along {R}."),
([(X,"मुझसे तेज़ तो हवा भी नहीं!")],f"Low close shot in clear morning light: {H} stands proudly on a mossy rock, paws on his hips, chin up, green hills behind him."),
([(N,"और यह कछुआ... इसे कहीं पहुँचने की जल्दी ही नहीं थी।")],f"Low side view in clear morning light: {K} walks slowly and calmly through green grass with small yellow flowers."),
([(X,"अरे कछुए! घर पहुँचते-पहुँचते बूढ़े हो जाओगे!")],f"Medium shot on {R}, clear morning light: {H} bends down, laughing, over {K}, who stands still and is only as tall as the hare's knees."),
([(T,"तो मुझसे दौड़ लगा लो। उस पहाड़ी वाले आम के पेड़ तक!")],f"Close shot in clear morning light: {K} looks up with a calm, confident smile, one big mango tree on a distant hilltop behind him."),
([(X,"तुम? और मुझसे दौड़? चलो, मंज़ूर है!")],f"Close shot in clear morning light: {H} lies on his back in green grass, holding his belly and laughing."),
([(N,"अगली सुबह, पूरा जंगल दौड़ देखने जमा हो गया।")],f"Wide shot in misty early morning light: cartoon deer, cartoon monkeys, a cartoon peacock and cartoon squirrels stand in two rows along both sides of {R}, waiting excitedly. The path between them is empty."),
([(O,"सब तैयार? तो... दौड़ो!")],"Close shot in misty early morning light: a plump brown cartoon owl with big yellow eyes sits on a low branch and raises one wing high."),
([(N,"खरगोश तीर की तरह निकला, और पल भर में ओझल हो गया।")],f"Low back view in misty early morning light: {H} races away from the camera along {R}, growing tiny in the distance."),
([(N,"कछुए ने पहला क़दम रखा। फिर दूसरा। फिर तीसरा।")],f"Extreme close shot at ground level in morning light: two chunky smooth olive-green cartoon tortoise feet under the rim of a domed dark-brown shell step slowly along a narrow dirt path."),
([(N,"खरगोश ने एक ही छलाँग में नाला पार कर लिया।")],f"Wide side view in bright morning light: {H} leaps in one long jump over a small rocky stream between green banks."),
([(N,"आधे रास्ते पर उसने मुड़कर देखा। दूर-दूर तक कोई नहीं!")],f"Seen from behind in bright morning light: a lean sandy-brown cartoon hare with very long ears, a white tail and a small red scarf stands on top of a green hill and looks down at a long empty dirt path winding far below."),
([(X,"कछुआ तो शाम तक आएगा। थोड़ी देर सो लेता हूँ।")],f"Medium shot in bright morning light: {H} sits under {B} beside a dirt path, yawning widely."),
([(N,"ठंडी हवा चली, और खरगोश गहरी नींद में सो गया।")],f"Close shot in soft tree shade, bright morning light beyond: {H} sleeps on his side on green grass at the foot of {B}, smiling, his ears moving gently in the breeze."),
([(N,"उधर कछुआ नाले तक पहुँचा। पानी तेज़ था, पर वह रुका नहीं।")],f"Low side view in bright noon light: {K} wades slowly through a small rocky stream, clear water flowing around his shell."),
([(N,"फिर खड़ी चढ़ाई आई।"),(T,"एक क़दम... बस एक और।")],f"Low angle in hot noon light: {KD} climbs slowly up a steep stony hill path, straining but determined."),
([(N,"दोपहर हो गई। और कछुआ अभी आधे रास्ते भी नहीं पहुँचा था!")],f"High shot from above in hot midday sun: {K} walks alone along a winding dirt path over green hills with pale sunbaked rocks."),
([(N,"पेड़ के नीचे खरगोश सो रहा था। कछुए ने सोचा... जगा दूँ?")],f"Wide side view in warm afternoon light: {H} sleeps under {B} beside a dirt path, while {K}, half the hare's size, walks slowly past, his head turned towards the sleeping hare."),
([(T,"नहीं। सो जाना उसका फ़ैसला है। मेरा काम है चलते रहना।")],f"Close front view in warm afternoon light: {KD} walks towards the camera with a calm, determined face."),
([(N,"पहाड़ी से शोर उठा, और खरगोश की आँख खुली।"),(X,"अरे! शाम हो गई!")],f"Close shot in low golden late-afternoon light: {H} sits up suddenly on the grass under {B}, eyes wide with shock, ears straight up."),
([(N,"वह जान लगाकर दौड़ा। पर कछुआ पेड़ से बस दो क़दम दूर था!")],f"Side tracking shot in low golden late-afternoon light: {H} sprints desperately up a steep green hill path, ears flat back, scarf flying."),
([(N,"एक क़दम... और यह आख़िरी!")],f"Extreme close shot at ground level in low golden late-afternoon light: two chunky smooth olive-green cartoon tortoise feet under the rim of a domed dark-brown shell step slowly onto a dirt path covered with orange marigold petals."),
([(N,"लो, कछुआ जीत गया!")],f"Front view in low golden late-afternoon light on a hilltop: {K} stands smiling under an arch of orange marigold flowers, a big mango tree behind him, while cartoon deer, cartoon monkeys and a cartoon peacock jump with joy on both sides."),
([(X,"तुम जीत गए, दोस्त। मैं घमंड में सोता रहा, तुम चलते रहे।")],f"Medium shot in low golden late-afternoon light on a hilltop: {H} bows his head, tired and sad, in front of {K}, who stands still and is only as tall as the hare's knees."),
([(X,"चलो दोस्त, घर चलें। इस बार तुम्हारी चाल से!"),(N,"सीख: जो चलता रहता है, वही जीतता है।")],f"Seen from behind in deep orange sunset light: a lean sandy-brown cartoon hare with very long ears, a white tail and a small red scarf walks slowly down a green hill path beside a small cute 3D cartoon tortoise with smooth olive-green skin and a domed dark-brown shell, only as tall as the hare's knees."),
]
ch={1:"घमंडी खरगोश",7:"दौड़ शुरू",15:"कछुए की राह",20:"आख़िरी मोड़"}
sc=[]
for i,(l,p) in enumerate(A,1):
    s={"id":i}
    if i in ch: s["chapter"]=ch[i]
    s["lines"]=[{"who":w,"say":t} for w,t in l]; s["prompt"]=style+C(p)+end; sc.append(s)
v=lambda n,r,p:{"voice":f"hi-IN-{n}Neural","rate":r,"pitch":p}
d={"slug":"fable7","kind":"film","format":"landscape","title":"खरगोश और कछुआ","out":"Khargosh_aur_Kachhua_Full",
"source":"Aesop, Perry 226 (public domain), widely retold in India. Own Hindi retelling; the owl, the stream and the climb are our additions.",
"voices":{"narrator":v("Madhur","+0%","+0Hz"),"hare":v("Swara","+10%","+22Hz"),"tortoise":v("Madhur","-9%","-22Hz"),"owl":v("Madhur","-4%","+14Hz")},
"hook":{"who":"narrator","say":"कछुए ने सोते खरगोश को देखा... जगाए, या चुपचाप निकल जाए?","scene":18},"scenes":sc}
json.dump(d,open("films/fable7/story.json","w"),ensure_ascii=False,indent=1)
print(len(sc),"scenes",sum(len(x["say"].split()) for s in sc for x in s["lines"]),"words")
