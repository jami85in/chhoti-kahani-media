# story.json was edited by hand after this script (31 Dec). Do not re-run.
import json
style="Wide 16:9 landscape video, 8 seconds, stylised 3D animated family film look, rich natural colours. "
end=" No people. Natural ambient sounds only, no speech, no narration, no music, no text, no subtitles, no logo, no watermark."
L="a huge realistic-proportioned Asiatic lion with pale-gold fur, a curly black mane and a broad nose"
R="a tiny snow-white cartoon rabbit with long pink-lined ears and big dark eyes"
W="a wide old round stone well with a low mossy rim in a forest clearing"
D="cartoon deer, cartoon monkeys, a cartoon peacock and cartoon wild boars"
C=lambda s:s[0].upper()+s[1:]
N,X,B,E="narrator","rabbit","lion","deer"
A=[
([(N,"एक दहाड़ गूँजी... और पूरा जंगल चुप हो गया।")],f"Low angle in misty early morning light: {L} stands among tall sal trees on the forest floor and roars powerfully."),
([(N,"यह था भासुरक। भूख न हो, तब भी शिकार करता था।")],f"Front view in misty early morning light: {L} walks slowly towards the camera between tall sal trees, eyes narrow, heavy steps."),
([(N,"डर के मारे जानवर अपने घर छोड़कर भागने लगे।")],f"Side view in misty early morning light: {D} run together through a dense green forest, frightened, looking back."),
([(N,"आख़िर सब मिलकर उसके पास गए।"),(E,"महाराज, शिकार छोड़ दीजिए। रोज़ एक जानवर ख़ुद आ जाएगा।")],f"Wide shot in soft morning light in front of a dark rocky cave: {L} sits on a flat rock, while {D} stand facing him with bowed heads."),
([(B,"मंज़ूर है! पर एक दिन भी चूके, तो कोई नहीं बचेगा!")],f"Close shot in soft morning light in front of a dark rocky cave: {L} looks down with a cold, proud half smile."),
([(N,"फिर रोज़ एक नाम चुना जाता। और रोज़ एक घर सूना हो जाता।")],"Dim blue evening light: a cartoon deer stands alone with lowered head beside an empty bed of flattened grass under a big tree."),
([(N,"एक दिन बारी आई... सबसे नन्हे खरगोश की।")],f"Wide shot in soft morning light in a forest clearing: {R} stands alone in the middle, while {D} stand in a half circle behind him, looking at him sadly."),
([(X,"मैं जाऊँगा। पर... ज़रा आराम से।")],f"Close shot in soft morning light in a green forest: {R} looks up calmly with a small clever smile."),
([(N,"रास्ते में एक पुराना कुआँ मिला। खरगोश ने झाँका... और ठिठक गया।")],f"Side view in bright midday light: {R} stands on the rim of {W} and looks down into it."),
([(N,"पानी में एक और खरगोश था। हूबहू वैसा ही!")],"Over-the-shoulder view in bright midday light: a tiny snow-white cartoon rabbit with long pink-lined ears and big dark eyes looks over the low mossy rim of a wide old round stone well, his own face mirrored flat on the dark water."),
([(X,"भूखा शेर सोचता कम है। थोड़ा इंतज़ार कराते हैं।")],f"Medium shot in bright midday light: {R} sits relaxed on the grass, leaning back against {W}, looking up at the sky with a sly little smile."),
([(N,"उधर भासुरक गुफ़ा के बाहर चक्कर काट रहा था।")],f"High wide view in hot afternoon light: {L} paces angrily in front of a dark rocky cave, tail whipping."),
([(B,"इतनी देर! और भेजा भी तो यह... मुट्ठी भर का खरगोश!")],f"Side view in hot afternoon light in front of a dark rocky cave: {L} lowers his giant head right in front of {R}, who stands still, no taller than the lion's ankle."),
([(X,"महाराज, रास्ते में मुझे एक दूसरे शेर ने रोक लिया था।")],f"Close shot in hot afternoon light: {R} stands on his hind legs with folded front paws and looks up with an innocent face, grey rocks behind him."),
([(X,"वह बोला... राजा तो मैं हूँ! यह भासुरक कौन होता है?")],f"Medium shot in hot afternoon light: {R} stands upright in front of a dark rocky cave, chest puffed out proudly."),
([(B,"क्या? कहाँ है वह? मुझे अभी वहाँ ले चलो!")],f"Extreme close shot in hot afternoon light: the furious face of {L}, brows drawn down in an angry frown."),
([(N,"आगे-आगे नन्हा खरगोश, पीछे-पीछे ग़ुस्से में अंधा शेर।")],f"Wide side view in warm late afternoon light: {R} hops ahead along a narrow forest path, while {L} walks several steps behind him, scowling."),
([(X,"आपको आते देख वह इसी कुएँ में छिप गया, महाराज! झाँककर देखिए।")],f"Medium shot in warm late afternoon light: {R} stands on the rim of {W} looking down into it, while {L} stands behind him."),
([(N,"शेर ने झाँका। नीचे से एक शेर उसे घूर रहा था!")],"Over-the-shoulder view in warm late afternoon light: a huge realistic-proportioned Asiatic lion with pale-gold fur, a curly black mane and a broad nose looks over the low mossy rim of a wide old round stone well, his own angry face mirrored flat on the dark water."),
([(N,"वह दहाड़ा। और कुएँ से दुगुनी दहाड़ लौटी!")],f"Low side view in warm late afternoon light: {L} leans over the rim of {W} and roars down into it."),
([(N,"ग़ुस्से में वह अपनी ही परछाईं पर कूद पड़ा... और फिर कभी बाहर नहीं निकला।")],f"Wide shot in warm late afternoon light: a huge fountain of water splashes high out of {W}, while {R} stands on the grass far from the well, watching."),
([(N,"लौटकर खरगोश ने बस इतना कहा..."),(X,"अब किसी की बारी नहीं आएगी।")],f"Medium side view in golden evening light: {R} stands in a forest clearing with a calm smile, facing a cartoon deer and two cartoon monkeys who look at him in surprise."),
([(N,"इसीलिए पंचतंत्र कहता है... जिसके पास बुद्धि है, असली बल उसी के पास है।")],f"Wide shot in golden evening light in a forest clearing: {R} rides happily on the back of a cartoon deer, while cartoon monkeys and a cartoon peacock stand beside them, smiling."),
]
ch={1:"भासुरक का आतंक",7:"सबसे नन्हा खरगोश",12:"दूसरा शेर",18:"कुएँ का राज़"}
sc=[]
for i,(l,p) in enumerate(A,1):
    s={"id":i}
    if i in ch: s["chapter"]=ch[i]
    s["lines"]=[{"who":w,"say":t} for w,t in l]; s["prompt"]=style+C(p)+end; sc.append(s)
v=lambda n,r,p:{"voice":f"hi-IN-{n}Neural","rate":r,"pitch":p}
d={"slug":"fable1","kind":"film","format":"landscape","title":"शेर और चतुर खरगोश","out":"Sher_aur_Chatur_Khargosh_Full",
"source":"Panchatantra, Mitra-bheda: Bhasuraka the lion and the hare (public domain). Own Hindi retelling.",
"voices":{"narrator":v("Madhur","+0%","+0Hz"),"rabbit":v("Swara","+4%","+35Hz"),"lion":v("Madhur","-4%","-26Hz"),"deer":v("Swara","+0%","-6Hz")},
"hook":{"who":"narrator","say":"नन्हा खरगोश जान-बूझकर देर से आया... भूखे शेर के पास!","scene":13},"scenes":sc}
json.dump(d,open("films/fable1/story.json","w"),ensure_ascii=False,indent=1)
print(len(sc),"scenes",sum(len(x["say"].split()) for s in sc for x in s["lines"]),"words")
