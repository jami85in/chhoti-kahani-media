# First draft only: films/fable9/story.json was edited by hand afterwards and is the version in use. Do not re-run.
import json
style="Wide 16:9 landscape video, 8 seconds, stylised 3D animated family film look, warm colourful lighting. "
end=" Natural ambient sounds only, no speech, no narration, no music, no text, no subtitles, no logo, no watermark."
F="eight plump iridescent grey rock doves"; W="one pure snow-white dove with a white head and white body"
M="a small friendly brown mouse with big round ears"
H="a hunter in a brown turban and plain cream dhoti"
N,K,D,U="narrator","king","dove","mouse"
S=[
([(N,"घने जंगल के किनारे, एक पुराने बरगद पर, कबूतरों का झुंड रहता था।")],
 f"Early golden morning at the edge of a green Indian forest: {F} and {W} sit together on a thick branch of a huge old banyan tree with hanging roots. The camera slowly moves closer. No people."),
([(N,"उनका राजा था चित्रग्रीव: समझदार, और सबका ख़याल रखने वाला।")],
 f"Close shot on a thick banyan branch in golden morning light: {W} gently spreads one wing over two small grey rock doves sitting beside him, and they lean on him happily. No people."),
([(N,"एक दिन जंगल में एक शिकारी आया। उसने ज़मीन पर चावल बिखेरे, और अपना जाल तैयार रखा।")],
 f"Seen from behind, {H} walks in a green forest clearing and scatters white rice grains from a small cloth bag onto the bare brown earth; a folded brown rope net lies beside him. His face is not visible."),
([(N,"फिर वह झाड़ियों के पीछे छिपकर इंतज़ार करने लगा।")],
 f"In the foreground white rice grains lie on bare brown earth in a green forest clearing; in the background {H} crouches down and hides behind thick green bushes until only the top of his turban shows. No birds."),
([(N,"तभी कबूतरों का झुंड, खाने की तलाश में, उधर से गुज़रा।")],
 f"Wide aerial shot: {F}, led by {W}, fly in a loose group over the treetops of a green Indian forest in bright morning light. No people."),
([(D,"अरे वाह, देखो! नीचे चावल के दाने!")],
 f"Close shot in the air above a green forest: one small plump grey rock dove flaps his wings, looks down with wide excited eyes and an open beak, while other grey doves fly behind him. No people."),
([(K,"रुको! इस सुनसान जंगल में चावल कहाँ से आए? ज़रूर कुछ गड़बड़ है।")],
 f"Close shot: {W} sits on a low branch at the edge of a forest clearing, looks down with a worried, suspicious face and shakes his head slowly, while grey rock doves beside him listen. No people."),
([(D,"महाराज, बहुत भूख लगी है। बस थोड़ा-सा!"),(N,"कोई नहीं माना। राजा भी पीछे-पीछे उतरा।")],
 f"{F} fly down and land on the bare brown earth of a green forest clearing and eagerly peck at scattered white rice grains, while {W} lands last behind them, looking around carefully. No net, no people."),
([(N,"और तभी... ऊपर से जाल आ गिरा!")],
 f"{F} and {W} peck at white rice grains on the bare earth of a forest clearing; suddenly a wide brown rope net drops flat over the whole flock from above and covers all of them, and they flutter in surprise under it. No people."),
([(N,"सब घबरा गए। हर कोई अपनी-अपनी ओर खींचने लगा, और जाल कसता ही गया।")],
 f"On the bare earth of a forest clearing, {F} and {W} are all under a brown rope net lying over them; each bird pulls in a different direction, flapping in a messy way, and the net stays on the ground. No people."),
([(D,"यह सब तुम्हारी वजह से हुआ!"),(N,"अब कबूतर आपस में झगड़ने लगे।")],
 f"Close shot under a brown rope net on the ground: two plump grey rock doves face each other and argue with ruffled feathers and open beaks, while other grey doves around them look upset. No people."),
([(K,"बस! मुसीबत में दोष नहीं, उपाय ढूँढते हैं।")],
 f"Close shot under a brown rope net on the ground of a forest clearing: {W} stands up tall in the middle with a calm, firm face, and the grey rock doves around him stop and turn to look at him. No people."),
([(K,"अकेले हम कमज़ोर हैं। पर सब एक साथ उड़ें, तो यह जाल भी उठ जाएगा।")],
 f"Under a brown rope net on the ground of a forest clearing, {W} spreads his wings wide while speaking, and {F} gather close around him in a circle, looking at him with hope. No people."),
([(K,"मेरे साथ! एक... दो... तीन... उड़ो!")],
 f"Low angle: under a brown rope net on the ground, {F} and {W} crouch side by side, all raise their wings at the same moment and begin to flap together strongly, dust and leaves blowing around them. No people."),
([(N,"सारे पंख एक साथ फड़फड़ाए। जाल ज़मीन से उठा... और ऊपर, और ऊपर!")],
 f"{F} and {W} fly straight up from a forest clearing into the blue sky, lifting a big brown rope net that is draped over their backs and hangs down around them; the camera rises with them. No people."),
([(N,"शिकारी दौड़ता हुआ आया। पर कबूतर तो उसका जाल ही ले उड़े थे!")],
 f"Seen from behind, {H} runs across a forest clearing with his arms raised, looking up at a small faraway flock of doves carrying a brown net high in the blue sky."),
([(N,"उसने सोचा, ये लड़ेंगे और गिर पड़ेंगे। पर वे साथ उड़ते रहे, और वह पीछे छूट गया।")],
 f"Wide shot at golden hour: {F} and {W} fly together in a tight group over green hills and a shining river, carrying a big brown rope net draped over them. No people."),
([(D,"पर महाराज, इस जाल से निकलेंगे कैसे?"),(K,"मेरा पुराना मित्र, चूहा हिरण्यक, इसे काट देगा।")],
 f"Close side shot in the golden evening sky: {W} flies in front and turns his head back to speak kindly to a small grey rock dove flying beside him, a brown rope net draped over both of them. No people."),
([(N,"वे एक पहाड़ी पर उतरे। आहट सुनकर हिरण्यक ने बिल से झाँका।")],
 f"On a grassy hill with small white flowers, {F} and {W} land softly on the grass under a brown rope net lying over them, next to a small round mouse burrow; {M} peeks out of the burrow. No people."),
([(U,"मित्र चित्रग्रीव! यह क्या हुआ? रुको, मैं अभी तुम्हारा जाल काटता हूँ।")],
 f"On a grassy hill, {M} runs out of his burrow to {W} who sits under a brown rope net, and the mouse grabs the rope with his little paws, looking worried. Grey doves sit behind under the net. No people."),
([(K,"नहीं मित्र, पहले मेरे साथी। ये मेरे भरोसे हैं। मुझे आख़िर में छुड़ाना।")],
 f"Close shot on a grassy hill: {W} under a brown rope net gently shakes his head and points with one wing to the grey rock doves beside him, while {M} looks up at him with big touched eyes. No people."),
([(U,"सच्चा राजा वही, जो पहले अपनों की सोचे!"),(N,"फिर उसने सारी रस्सियाँ कुतर डालीं।")],
 f"Close shot on a grassy hill: {M} quickly gnaws through the thick ropes of a brown net with his teeth, the ropes snap one by one, and grey rock doves step out free from under the net. No people."),
([(N,"आख़िर में राजा भी आज़ाद हुआ, और पूरा झुंड ख़ुशी से झूम उठा।")],
 f"On a grassy hill, {F} and {W} flutter and hop happily, completely free, around {M} who jumps with joy; a torn brown rope net lies on the grass behind them. No people."),
([(N,"सीख: एकता में बल है। और सच्चा मित्र वही, जो मुसीबत में काम आए।")],
 f"Beautiful orange sunset: {F} and {W} sit in a row on a thick banyan branch, and {M} sits beside the white dove, all looking at the sunset together peacefully. The camera slowly moves back. No people."),
]
PX={3: 'Seen from behind, {H} stands on a wide open patch of bare brown earth in bright morning light, a green forest far in the background, and scatters white rice grains from a small cloth bag onto the ground; a folded brown rope net hangs over his shoulder. His face is not visible.', 4: 'In the foreground white rice grains lie on bare brown earth in bright morning light; in the background, behind thick green bushes, only the top of a brown turban is visible, slowly sinking down until it is hidden. No birds.', 8: '{F} fly down and land on a wide open patch of bare brown earth in bright morning light, a green forest far in the background, and eagerly peck at scattered white rice grains; {W} lands last behind them and looks around carefully. No net, no people.', 9: 'On a wide open patch of bare brown earth in bright morning light, a green forest far in the background, {F} and {W} peck at white rice grains; suddenly a wide brown rope net drops flat from above over the whole flock and covers all of them on the ground, and they flutter in surprise under it. No people.', 10: 'High angle: on a wide open patch of bare brown earth in bright morning light, a green forest far in the background, {F} and {W} are all under a flat brown rope net lying on top of them on the ground; each bird pulls in a different direction, flapping in a messy way, and the net stays on the ground. No people.', 11: 'Close shot of two plump grey rock doves under a brown rope net lying on the ground, bright morning light: they face each other and argue with ruffled feathers and open beaks. Bare brown earth around them. No people.', 12: 'Close shot in bright morning light: {W} stands up tall with a calm, firm face under a brown rope net lying over him on bare brown earth, and grey rock doves around him stop and turn to look at him. No trees, no people.', 13: 'Extreme close shot on bare brown earth in bright morning light: one small plump grey rock dove under a brown rope net tugs one thick rope with his beak; the heavy net lies flat on the ground and does not move. No trees, no people.', 14: 'Low angle on bare brown earth in bright morning light: under a brown rope net lying over them, {F} and {W} crouch side by side, all raise their wings at the same moment and flap strongly together, dust blowing around them. No trees, no people.', 15: 'Camera high above, looking straight down: {F} and {W} fly up towards the camera, wings flapping together, a wide brown rope net lying flat on top of their backs like a blanket; bare brown earth far below. No trees, no people.', 16: 'Seen from behind, {H} runs across a wide open field of bare brown earth with his arms raised, looking up at a small faraway flock of doves flying away high in the bright blue sky.', 17: 'Very wide shot at golden hour: a tiny tight flock of doves, bundled under a brown rope net, crosses a huge open sky above green hills and a shining river. No people.', 18: 'Close shot of two heads in golden evening sky, seen through the brown rope mesh covering them: {W} turns to speak kindly to one small grey rock dove. No people.', 19: 'Low shot on a treeless grassy hill in golden evening light: in the foreground {M} peeks out of a small round burrow; behind him a flock of grey doves and {W} sits on the grass under a flat brown rope net. No people.', 20: 'On a treeless grassy hill in golden evening light: {M} stands beside {W}, who sits under a brown rope net lying over him; the mouse holds one thick rope with his little paws and looks worried. No people.', 21: 'Close shot on a treeless grassy hill in golden evening light: {W} under a brown rope net gently shakes his head and points with one wing towards grey rock doves beside him, while {M} looks up at him with big touched eyes. No people.', 22: 'Extreme close shot in golden evening light: {M} gnaws one thick brown rope with his teeth until it snaps. Blurred grass behind. No birds, no people.', 23: 'On a treeless grassy hill in golden evening light, {F} and {W} flutter and hop happily, completely free, around {M} who jumps with joy; a torn brown rope net lies flat on the grass behind them. No people.'}
S=[(L,(PX[k+1].format(F=F,W=W,M=M,H=H) if k+1 in PX else p)) for k,(L,p) in enumerate(S)]
CH={1:"चित्रग्रीव का झुंड",9:"जाल में फँसे",15:"एक साथ उड़ान",19:"मित्र हिरण्यक",24:"सीख"}
st={"slug":"fable9","kind":"film","format":"landscape","title":"कबूतर और जाल","out":"Kabootar_aur_Jaal_Full",
"source":"Hitopadesha (Mitralabha) / Panchatantra (Mitra-samprapti): Chitragriva the dove king and Hiranyaka the mouse; public domain. Own Hindi retelling.",
"voices":{"narrator":{"voice":"hi-IN-MadhurNeural","rate":"+0%","pitch":"+0Hz"},"king":{"voice":"hi-IN-MadhurNeural","rate":"-6%","pitch":"-14Hz"},
"dove":{"voice":"hi-IN-SwaraNeural","rate":"+8%","pitch":"+28Hz"},"mouse":{"voice":"hi-IN-SwaraNeural","rate":"+6%","pitch":"+45Hz"}},
"hook":{"who":"narrator","say":"शिकारी के जाल में फँसे कबूतर... जाल समेत कैसे उड़ गए?","scene":15},
"scenes":[{"id":i+1,**({"chapter":CH[i+1]} if i+1 in CH else {}),"lines":[{"who":w,"say":t} for w,t in L],"prompt":style+p[0].upper()+p[1:]+end} for i,(L,p) in enumerate(S)]}
json.dump(st,open("films/fable9/story.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
print(len(S),sum(len(t.split()) for L,_ in S for _,t in L),"words")
