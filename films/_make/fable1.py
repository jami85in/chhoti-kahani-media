import json
style="Wide 16:9 landscape video, 8 seconds, stylised 3D animated family film look, rich natural colours. "
end=" No people. Natural ambient sounds only, no speech, no narration, no music, no text, no subtitles, no logo, no watermark."
L="a huge pale-gold cartoon lion with a very big curly black mane and a broad nose"
R="a tiny snow-white cartoon rabbit with long pink-lined ears and big dark eyes"
W="an old round stone well with a low mossy rim in a forest clearing"
D="cartoon deer, cartoon monkeys, a cartoon peacock and cartoon wild boars"
C=lambda s:s[0].upper()+s[1:]
N,X,B,E="narrator","rabbit","lion","deer"
A=[
([(N,"एक दहाड़ गूँजी... और पूरा जंगल चुप हो गया।")],f"Low angle in misty early morning light: {L} stands on a high grey rock above a dense green Indian forest and roars powerfully."),
([(N,"यह था भासुरक। भूख न हो, तब भी शिकार करता।")],f"Front view in misty early morning light: {L} walks slowly towards the camera between tall sal trees, eyes narrow, heavy steps."),
([(N,"डर के मारे जानवर अपने घर छोड़कर भागने लगे।")],f"Side view in misty early morning light: {D} run together through a dense green forest, frightened, looking back."),
([(N,"आख़िर सब मिलकर उसके पास गए।"),(E,"महाराज, रोज़ एक जानवर ख़ुद आपके पास आएगा।")],f"Wide shot in soft morning light in front of a dark rocky cave: {L} sits on a flat rock, while {D} stand low before him with bowed heads."),
([(B,"मंज़ूर है! पर एक दिन भी चूके, तो कोई नहीं बचेगा!")],f"Close shot in soft morning light in front of a dark rocky cave: {L} looks down with a cold, proud half smile."),
([(N,"फिर रोज़ एक नाम चुना जाता। और रोज़ एक घर सूना हो जाता।")],"Dim blue evening light: an empty round nest of dry grass lies under a big tree in a dense forest, a few leaves falling slowly on it, while a cartoon mother deer stands beside it with lowered head."),
([(N,"एक दिन बारी आई... सबसे नन्हे खरगोश की।")],f"Wide shot in soft morning light in a forest clearing: {R} stands alone in the middle, while {D} stand around him in a circle, looking at him sadly."),
([(X,"मैं जाऊँगा। पर... ज़रा आराम से।")],f"Close shot in soft morning light in a green forest: {R} looks up calmly with a small clever smile."),
([(N,"रास्ते में एक पुराना कुआँ था। उसने झाँका, और रुक गया।")],f"Side view in bright midday light: {R} stands on the rim of {W} and looks down into it."),
([(N,"पानी में एक और खरगोश था। हूबहू वैसा ही!")],"View straight down into a round stone well in bright midday light: the clear reflection of a tiny snow-white cartoon rabbit with long pink-lined ears looks up from the dark still water, small ripples moving."),
([(N,"वह मुस्कुराया... और वहीं धूप में बैठ गया।")],f"Medium shot in bright midday light: {R} sits relaxed on the grass, leaning back against {W}, eyes closed, smiling."),
([(N,"उधर भूखा शेर गुफ़ा के बाहर चक्कर काट रहा था।")],f"Wide side view in hot afternoon light: {L} paces angrily in front of a dark rocky cave, tail whipping."),
([(B,"इतनी देर! और भेजा भी तो यह... मुट्ठी भर का खरगोश!")],f"Side view in hot afternoon light in front of a dark rocky cave: {L} lowers his giant head right in front of {R}, who is smaller than the lion's paw and stands still."),
([(X,"महाराज, रास्ते में मुझे एक दूसरे शेर ने रोक लिया था।")],f"Close shot in hot afternoon light: {R} stands on his hind legs with folded front paws and looks up with an innocent face, grey rocks behind him."),
([(X,"वह बोला... इस जंगल का राजा तो मैं हूँ!")],f"Medium shot in hot afternoon light: {R} stands on a small stone, chest out, both front paws on his hips, acting like a proud king."),
([(B,"क्या? कहाँ है वह? मुझे अभी वहाँ ले चलो!")],f"Extreme close shot in hot afternoon light: the furious face of {L}, eyes burning with anger, mane shaking."),
([(N,"आगे-आगे नन्हा खरगोश, पीछे-पीछे ग़ुस्से में अंधा शेर।")],f"Wide side view in warm late afternoon light: {R} hops ahead along a narrow forest path, while {L} stomps close behind him."),
([(X,"वह इसी के अंदर रहता है, महाराज। झाँककर देखिए।")],f"Medium shot in warm late afternoon light: {R} stands on the rim of {W} and points down into it with one paw, while {L} stands beside the well and stares at it."),
([(N,"शेर ने झाँका। नीचे से एक शेर उसे घूर रहा था!")],"View straight down into a round stone well in warm late afternoon light: the clear reflection of a huge pale-gold cartoon lion with a very big curly black mane stares up angrily from the dark still water."),
([(N,"वह दहाड़ा। और कुएँ से दुगुनी दहाड़ लौटी!")],f"Low side view in warm late afternoon light: {L} leans over the rim of {W} and roars down into it, his mane blown back by the echo."),
([(N,"ग़ुस्से में उसने छलाँग लगा दी... अपनी ही परछाईं पर!")],f"Wide shot in warm late afternoon light: a huge fountain of water splashes high out of {W}, while {R} stands on the grass at a safe distance and covers his eyes with his ears."),
([(N,"लौटकर खरगोश ने बस इतना कहा..."),(X,"अब किसी की बारी नहीं आएगी।")],f"Front view in golden evening light: {R} walks out of the forest into a clearing with a calm smile, water drops on his fur."),
([(N,"सीख: ताक़त बड़ी हो सकती है। पर सूझ-बूझ उससे भी बड़ी है।")],f"Wide shot in golden evening light in a forest clearing: {R} rides happily on the back of a cartoon deer, while cartoon monkeys and a cartoon peacock dance around them."),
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
"hook":{"who":"narrator","say":"एक नन्हा खरगोश... भूखे शेर के सामने। और वह जान-बूझकर देर से आया है।","scene":13},"scenes":sc}
json.dump(d,open("films/fable1/story.json","w"),ensure_ascii=False,indent=1)
print(len(sc),"scenes",sum(len(x["say"].split()) for s in sc for x in s["lines"]),"words")
