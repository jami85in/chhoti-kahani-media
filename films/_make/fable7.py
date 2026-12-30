import json
style="Wide 16:9 landscape video, 8 seconds, stylised 3D animated family film look, rich natural colours. "
end=" No people. Natural ambient sounds only, no speech, no narration, no music, no text, no subtitles, no logo, no watermark."
H="a lean sandy-brown cartoon hare with very long ears, big brown eyes, a white tail and a small red scarf around his neck"
K="a small olive-green cartoon tortoise with a domed dark-brown shell and kind round black eyes"
R="a narrow dirt path through bright green rolling hills after the monsoon"
C=lambda s:s[0].upper()+s[1:]
N,X,T,O="narrator","hare","tortoise","owl"
A=[
([(N,"हरी पहाड़ियों के बीच एक खरगोश रहता था। दौड़ने में उसका कोई जवाब नहीं था।")],f"Wide tracking shot in clear morning light: {H} runs very fast along {R}."),
([(X,"मुझसे तेज़ तो हवा भी नहीं!")],f"Low close shot in clear morning light: {H} stands proudly on a mossy rock, paws on his hips, chin up, green hills behind him."),
([(N,"वहीं रहता था एक कछुआ, जो हर काम आराम से करता था।")],f"Low side view in clear morning light: {K} walks slowly and calmly through green grass with small yellow flowers."),
([(X,"अरे कछुए! घर पहुँचते-पहुँचते बूढ़े हो जाओगे!")],f"Medium shot on {R}, clear morning light: {H} hops in a circle around {K}, laughing, while the tortoise keeps walking calmly."),
([(T,"तो दौड़ लगा लो। उस पहाड़ी वाले आम के पेड़ तक!")],f"Close shot in clear morning light: {K} lifts his head and looks up with a calm, confident smile, green grass around him."),
([(X,"तुम? और मुझसे दौड़? चलो, मंज़ूर है!")],f"Close shot in clear morning light: {H} lies on his back in green grass, holding his belly and laughing."),
([(N,"अगली सुबह, पूरा जंगल दौड़ देखने जमा हो गया।")],f"Wide shot in misty early morning light: deer, monkeys, a peacock and squirrels stand in two rows along both sides of {R}, waiting excitedly. The path between them is empty."),
([(O,"तैयार... एक... दो... तीन!")],"Close shot in misty early morning light: a plump brown owl with big yellow eyes sits on a low branch and raises one wing high."),
([(N,"खरगोश तीर की तरह निकला, और पल भर में ओझल हो गया।")],f"Low front view in misty early morning light: {H} races towards the camera along {R}, a cloud of dust behind him."),
([(N,"कछुए ने पहला क़दम रखा। फिर दूसरा। फिर तीसरा।")],f"Extreme close shot at ground level in morning light: the short olive-green front legs of {K} step slowly along a dirt path, one step after another."),
([(N,"खरगोश ने एक ही छलाँग में नाला पार कर लिया।")],f"Wide side view in bright morning light: {H} leaps in one long jump over a small rocky stream between green banks."),
([(N,"आधे रास्ते पर उसने मुड़कर देखा। दूर-दूर तक कोई नहीं!")],f"Seen from behind in bright late morning light: {H} stands on top of a green hill and looks down at a long empty dirt path winding far below."),
([(X,"कछुआ तो शाम तक आएगा। थोड़ी देर सो लेता हूँ।")],f"Medium shot in bright late morning light: {H} sits under a big shady tree beside a dirt path, stretches his arms and yawns widely."),
([(N,"ठंडी हवा चली, और खरगोश गहरी नींद में सो गया।")],f"Close shot in soft tree shade: {H} sleeps on his side on green grass, smiling, his ears moving gently in the breeze."),
([(N,"उधर कछुआ नाले तक पहुँचा। पानी तेज़ था, पर वह रुका नहीं।")],f"Low side view in bright noon light: {K} wades slowly through a small rocky stream, clear water flowing around his shell."),
([(N,"फिर खड़ी चढ़ाई आई।"),(T,"एक क़दम... बस एक और।")],f"Low angle in hot noon light: {K} climbs slowly up a steep stony hill path, straining but determined."),
([(N,"तेज़ धूप में पत्थर तप रहे थे। पर कछुआ चलता रहा।")],f"Very wide shot from high above in hot afternoon sun: {K}, tiny in the huge landscape, walks alone along a long winding dirt path over dry stony hills."),
([(N,"आगे पेड़ के नीचे खरगोश अब भी सो रहा था। कछुआ चुपचाप निकल गया।")],f"Wide side view in warm afternoon light: {K} walks slowly along a dirt path in the foreground, while {H} sleeps on the grass under a big shady tree in the background."),
([(T,"मुझे तो बस चलते रहना है।")],f"Close front view in warm afternoon light: {K} walks towards the camera with a calm, determined face."),
([(N,"सूरज ढलने लगा, तब खरगोश की आँख खुली।"),(X,"अरे! इतनी देर!")],f"Close shot in orange sunset light: {H} sits up suddenly on the grass under a tree, eyes wide with shock, ears straight up."),
([(N,"वह जान लगाकर दौड़ा। इतना तेज़ वह पहले कभी नहीं दौड़ा था।")],f"Side tracking shot in orange sunset light: {H} sprints desperately up a steep hill path, ears flat back, scarf flying."),
([(N,"पर कछुआ आख़िरी क़दम रख चुका था। वह जीत गया!")],f"Front view in golden sunset light on a hilltop: {K} walks under an orange marigold garland hanging between two wooden posts beside a big mango tree, while deer, monkeys and a peacock jump with joy on both sides."),
([(X,"तुम जीत गए, दोस्त। मैं अपने घमंड से हार गया।")],f"Medium shot in golden sunset light on a hilltop: {H}, tired and sad, bows his head in front of {K}, who smiles up at him kindly."),
([(N,"सीख: सिर्फ़ तेज़ होना काफ़ी नहीं। जो रुकता नहीं, वही पहुँचता है।")],f"Seen from behind in deep orange sunset light: {H} and {K} sit side by side on a green hilltop under a big mango tree and look at the sunset over the hills. The camera slowly moves back."),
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
"voices":{"narrator":v("Madhur","+0%","+0Hz"),"hare":v("Swara","+10%","+22Hz"),"tortoise":v("Madhur","-10%","-10Hz"),"owl":v("Madhur","-4%","+14Hz")},
"hook":{"who":"narrator","say":"सबसे तेज़ खरगोश... सबसे धीमे कछुए से कैसे हार गया?","scene":18},"scenes":sc}
json.dump(d,open("films/fable7/story.json","w"),ensure_ascii=False,indent=1)
print(len(sc),"scenes",sum(len(x["say"].split()) for s in sc for x in s["lines"]),"words")
