"""Fahrlinie, Halte und Hinweise der MS Rhy City nach data/schiff.json: python3 tools/prep_schiff_linie.py && python3 tools/schiff_pruefen.py --schreiben
Grundlinie aus docs/recherche/schiff.md 1.2; an den vier Halten und der Holzbrücke so geändert, dass ein 49.9-m-Rumpf nirgends Ufer oder Pfeiler berührt."""
import json,re
t=open('docs/recherche/schiff.md').read(); l=t.split('```')[1]
P=[[float(a),float(b)] for a,b in re.findall(r'\[([\d.]+),([\d.]+)\]',l)]
def ers(P,a,b,neu):  # Punkte mit a<=x<=b ersetzen
    i=[k for k,p in enumerate(P) if a<=p[0]<=b]; return P[:i[0]]+neu+P[i[-1]+1:]
P=ers(P,700,900,[[793,77.6],[823,75.6],[860,81],[900,97],[945,118]])
P=ers(P,4400,4950,[[4420,34],[4500,14],[4560,-1],[4620,-3.5],[4650,2.4],[4679,9.7],[4710,18.5],[4750,36],[4800,64],[4900,116],[5000,167]])
P=ers(P,8630,9200,[[8634,430],[8720,450],[8780,460],[8806,461.3],[8831,460.8],[8858,455],[8890,437],[8925,416],[8961.7,410.6],[8989.8,421],[9018,431.35],[9046.2,441.7],[9074.3,452.1],[9110,463],[9170,476],[9260,497],[9400,535]])
P=ers(P,16900,17100,[[16920,3664],[16960,3692.5],[16988,3720],[17015.2,3747.3]])
S={"linie":P,"halte":[{"n":"Schaffhausen","x":793,"z":77.6,"bx":792.3,"bz":71.4,"r":[30,-3]},{"n":"Büsingen","x":4679,"z":9.7,"bx":4680.5,"bz":3.9,"r":[0.97,0.25]},{"n":"Diessenhofen","x":8831,"z":460.8,"bx":8831,"bz":467.2,"r":[1,0]},{"n":"Stein am Rhein","x":17015.2,"z":3747.3,"bx":17019.4,"bz":3743,"r":[0.715,0.699]}]}
S["punkte"]=[dict(zip(("n","x","z","voraus","t"),p)) for p in [
 ("Munot",672,-110,0,"Die Rundfestung über der Stadt entstand zwischen 1564 und 1589."),
 ("Klostergut Paradies",3311,1139,0,"Das frühere Klarissenkloster gehört seit 1918 zu Georg Fischer; heute ist hier die Eisenbibliothek."),
 ("Büsingen",4760,-60,0,"Die deutsche Gemeinde ist ganz von der Schweiz umgeben."),
 ("Schaaren",4990,330,0,"Alte Rheinläufe und Auenwald stehen hier unter Schutz."),
 ("Bergkirche St. Michael",5483,-350,0,"Die Kirche auf dem Hügel wird 1095 zum ersten Mal erwähnt."),
 ("St. Katharinental",7940,420,0,"Das frühere Kloster der Dominikanerinnen ist heute eine Klinik."),
 ("Holzbrücke Diessenhofen",9018,431,1,"Gedeckte Brücke von 1816. Für niedrige Brücken senkt das Schiff sein Dach."),
 ("Gailingen",9150,60,0,"Hier lebte im 19. Jahrhundert eine grosse jüdische Landgemeinde; ein Museum erzählt davon."),
 ("Bibermühle",13094,1584,0,"Hier mündet die Biber in den Rhein."),
 ("Eisenbahnbrücke Hemishofen",15306,2333,1,"Die Eisenbrücke der Nationalbahn wurde 1875 eröffnet."),
 ("Burg Hohenklingen",17160,2970,0,"Die Burg steht rund 200 Meter über dem Rhein und stammt aus dem frühen 13. Jahrhundert."),
 ("Kloster St. Georgen",17290,3860,1,"König Heinrich II. verlegte das Kloster 1007 vom Hohentwiel nach Stein; heute ist es ein Museum.")]]
# ruhig = langsam, wo es etwas zu sehen gibt: [von m, bis m]
S["ruhig"]=[[0,650],[2780,3050],[4500,5250],[8250,9450],[14000,14150],[16250,16550],[18250,19000]]
json.dump(S,open('data/schiff.json','w'),ensure_ascii=False,separators=(',',':'))
