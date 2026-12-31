import json
style="Wide 16:9 landscape video, 8 seconds, stylised 3D animated family film look, rich natural colours. "
end=" No people. Natural ambient sounds only, no speech, no narration, no music, no text, no subtitles, no logo, no watermark."
K="a slim glossy black cartoon crow with a grey neck and big bright brown eyes"
S="a tiny round brown cartoon sparrow with a cream belly"
P="a big round reddish-brown clay water pot with an open mouth"
Y="a sunny old village courtyard with pale mud walls"
C=lambda s:s[0].upper()+s[1:]
N,X,G="narrator","crow","sparrow"
A=[
([(N,"आसमान से जैसे आग बरस रही थी।")],"Wide shot in harsh white midday sun: a dry golden Indian countryside with bare fields and a few small mud huts, hot air shimmering over the ground."),
([(N,"तालाब सूख चुका था। कुएँ भी सूख चुके थे।")],"Low wide shot in harsh midday sun: the dry bed of a village pond, covered with deep cracks, an old wooden boat lying on the cracked mud."),
([(N,"और इसी धूप में उड़ रहा था एक कौआ... सुबह से प्यासा।")],f"Side tracking shot in harsh midday sun: {K} flies slowly and tiredly over dry golden fields."),
([(X,"बस एक घूँट पानी... कहीं तो होगा।")],f"Close shot in harsh midday sun: {K} sits on a bare dry branch, beak open, breathing hard, shoulders low."),
([(N,"तभी दूर एक आँगन में, नीम के नीचे, कुछ दिखा।")],f"High wide shot from above in bright midday sun: {Y}, one green neem tree in the middle, and {P} standing in its shade."),
([(X,"घड़ा! और इसमें पानी भी है!")],f"Medium shot in dappled neem shade in {Y}: {K} stands on the rim of {P} and looks down into it with wide happy eyes."),
([(N,"पर पानी बहुत नीचे था। चोंच वहाँ तक पहुँची ही नहीं।")],f"Side view in dappled neem shade: {K} stands on the rim of {P}, his whole head deep inside the pot, tail up, wings half open for balance."),
([(G,"रहने दो भाई। मैं सुबह से कोशिश कर रही हूँ।")],f"Close shot in dappled neem shade: {S} sits on a low pale mud wall and looks sadly to the side."),
([(N,"कौए ने घड़े को धक्का दिया। घड़ा हिला तक नहीं।")],f"Low side view in dappled neem shade in {Y}: {K} leans his whole body against {P} and pushes hard with his feet on the dusty ground; the heavy pot does not move."),
([(N,"थककर वह दीवार पर जा बैठा। पानी पास था... और बहुत दूर भी।")],f"Wide shot in dappled neem shade in {Y}: {K} sits with drooping wings on a low pale mud wall, while {P} stands on the ground just below him."),
([(N,"तभी दीवार से एक कंकड़ लुढ़का... और सीधा घड़े में जा गिरा। छप!")],f"Close shot from above in bright afternoon light: one small grey pebble drops through the open mouth of {P} into the water below, making a small splash."),
([(X,"रुको... पानी ज़रा-सा ऊपर आया क्या?")],f"Extreme close shot in bright afternoon light: the face of {K}, head tilted, eyes slowly growing wide with a sudden idea."),
([(N,"उसने एक कंकड़ उठाया, और घड़े में डाल दिया। फिर दूसरा।")],f"Medium shot in bright afternoon light in {Y}: {K} stands on the rim of {P} and holds one small grey pebble in his beak above the open mouth of the pot."),
([(G,"कंकड़ों से? ऐसे तो शाम हो जाएगी!"),(X,"तो हो जाए।")],f"Medium shot in bright afternoon light in {Y}: {S} sits on a low pale mud wall and stares in surprise at {K}, who stands on the ground beside a few small grey pebbles."),
([(N,"एक कंकड़... एक और... और फिर एक और।")],f"Low close shot at ground level in warm late afternoon light: {K} walks across the dusty ground of a village courtyard, carrying one small grey pebble in his beak."),
([(N,"धूप ढलती गई। और पानी चढ़ता गया।")],f"Close shot from above in warm late afternoon light: {P}, filled with small grey pebbles, clear water shining just below its rim, tiny ripples on the surface."),
([(N,"और फिर... पानी उसकी चोंच तक आ पहुँचा।")],f"Close side view in golden evening light: {K} stands on the rim of {P} and dips his beak into clear water that reaches the rim."),
([(X,"आओ बहन, तुम भी पियो। पानी सबका है।")],f"Medium shot in golden evening light in {Y}: {K} and {S} stand on opposite sides of the rim of {P}, filled to the rim with clear water, and look at each other happily."),
([(N,"बड़ी मुश्किल का रास्ता हमेशा बड़ा नहीं होता। कभी वह एक कंकड़ जितना छोटा होता है।")],f"Wide shot in soft orange evening light: {Y} with one neem tree, many small birds sitting around {P} and drinking, long shadows on the ground."),
]
ch={1:"तपती दोपहर",6:"घड़े का पानी",11:"एक कंकड़",15:"बूँद-बूँद ऊपर"}
sc=[]
for i,(l,p) in enumerate(A,1):
    s={"id":i}
    if i in ch: s["chapter"]=ch[i]
    s["lines"]=[{"who":w,"say":t} for w,t in l]; s["prompt"]=style+C(p)+end; sc.append(s)
v=lambda n,r,p:{"voice":f"hi-IN-{n}Neural","rate":r,"pitch":p}
d={"slug":"fable6","kind":"film","format":"landscape","title":"प्यासा कौआ","out":"Pyaasa_Kauaa_Full",
"source":"Aesop, Perry 390 (public domain), told in Indian schools. Own Hindi retelling; the sparrow and the falling pebble are our additions.",
"voices":{"narrator":v("Madhur","-3%","+0Hz"),"crow":v("Madhur","+4%","+16Hz"),"sparrow":v("Swara","+6%","+38Hz")},
"hook":{"who":"narrator","say":"पानी सामने था... पर प्यास बुझाने का कोई रास्ता नहीं!","scene":7},"scenes":sc}
json.dump(d,open("films/fable6/story.json","w"),ensure_ascii=False,indent=1)
print(len(sc),"scenes",sum(len(x["say"].split()) for s in sc for x in s["lines"]),"words")
