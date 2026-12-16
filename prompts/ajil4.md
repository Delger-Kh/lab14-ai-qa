# Ажил 4 — Synthetic өгөгдөл

## Хувилбар 1

- AI: Claude (Anthropic), загвар: Claude Opus 5.5
- Огноо: 2026-12-16
- Хэрэглээ: claude.ai чат

### Prompt

```
20 мөр зохиомол хэрэглэгчийн өгөгдөл CSV хэлбэрээр үүсгэ.
Баганууд: name,email,age,country,role (толгой мөртэй).
Өгөгдөл PII агуулаагүй, бодит мэт боловч БҮРЭН ЗОХИОМОЛ байх ёстой:
бодит хүний нэр/хаяг бүү ашигла, и-мэйлийг example.com/example.org/example.net
домэйнд үүсгэ. Зөвхөн CSV-г буцаа.
```

### AI-ийн түүхий хариулт

```csv
name,email,age,country,role
Ariunaa Bold,ariunaa.bold@example.com,29,Mongolia,developer
Temuulen Gan,temuulen.gan@example.com,34,Mongolia,tester
Sofia Lindqvist,sofia.lindqvist@example.org,41,Sweden,manager
Kenji Watanabe,kenji.watanabe@example.net,27,Japan,developer
Amara Okafor,amara.okafor@example.com,38,Nigeria,analyst
Lucas Moreau,lucas.moreau@example.org,45,France,manager
Nomin Erdene,nomin.erdene@example.com,23,Mongolia,intern
Diego Herrera,diego.herrera@example.net,31,Mexico,tester
Hannah Becker,hannah.becker@example.com,36,Germany,developer
Ravi Menon,ravi.menon@example.org,52,India,admin
Elena Petrova,elena.petrova@example.net,28,Kazakhstan,analyst
Bat-Erdene Tsog,baterdene.tsog@example.com,47,Mongolia,admin
Mia Thompson,mia.thompson@example.org,25,Canada,intern
Yuna Kim,yuna.kim@example.com,33,South Korea,developer
Oliver Nash,oliver.nash@example.net,39,Australia,manager
Selenge Dorj,selenge.dorj@example.com,30,Mongolia,tester
Mateo Rossi,mateo.rossi@example.org,44,Italy,analyst
Aylin Demir,aylin.demir@example.net,26,Turkey,developer
Noah Fischer,noah.fischer@example.com,58,Austria,admin
Saruul Ganbaatar,saruul.ganbaatar@example.org,22,Mongolia,intern
```

Шалгалт (`results/check-v1.txt`): `Мөрийн тоо: 20`, `Нийт асуудал: 0` — эхний өгөгдөл цэвэр.

## Хувилбар 2

- AI: Claude (Anthropic), загвар: Claude Opus 5.5 (шинэ хүсэлт)
- Огноо: 2026-12-16
- Өөрчлөлтийн шалтгаан: хувилбар 1-ийн prompt чанарын дүрмийг тодорхой заагаагүй — AI зөв таамагласан
  боловч энэ нь баталгаа биш. Хувилбар 2-т `check_data.py`-ийн шалгадаг дүрэм бүрийг prompt-д шууд
  бичиж, мөн монгол (кирилл) нэрийг нэмж бодит хэрэглээнд ойртуулсан.

### Prompt

```
20 мөр зохиомол хэрэглэгчийн өгөгдөл CSV хэлбэрээр үүсгэ.
Баганууд: name,email,age,country,role (толгой мөртэй).
PII агуулаагүй, бодит мэт боловч БҮРЭН ЗОХИОМОЛ: бодит хүний нэр/хаяг бүү ашигла.
Чанарын дүрэм (бүгдийг заавал хангана):
- Хоосон эсвэл зөвхөн зайтай талбар байхгүй, мөр бүр яг 5 талбартай.
- email: локал@домэйн.tld хэлбэр, '@' яг нэг, домэйн нь example.com/example.org/example.net.
- email бүх мөрөнд давтагдашгүй (том/жижиг үсэг ялгахгүйгээр).
- age: бүхэл тоо, 18-70 хооронд.
- role: developer, tester, manager, analyst, admin, intern-ийн аль нэг.
- Нэрийн 40 орчим хувь нь монгол (кирилл) нэр, бусад нь янз бүрийн улсынх.
Зөвхөн CSV-г буцаа.
```

### AI-ийн түүхий хариулт

```csv
name,email,age,country,role
Бат-Очир Ганзориг,batochir.g@example.com,31,Mongolia,developer
Номин-Эрдэнэ Түмэн,nominerdene.t@example.com,26,Mongolia,tester
Хулан Энхбаяр,khulan.e@example.org,42,Mongolia,manager
Тэмүүжин Сүхбат,temuujin.s@example.net,19,Mongolia,intern
Оюунаа Пүрэвдорж,oyunaa.p@example.com,55,Mongolia,admin
Lena Hoffmann,lena.hoffmann@example.org,37,Germany,analyst
Takeshi Mori,takeshi.mori@example.net,48,Japan,manager
Priya Nair,priya.nair@example.com,29,India,developer
Gabriel Silva,gabriel.silva@example.org,33,Brazil,tester
Ingrid Solberg,ingrid.solberg@example.net,61,Norway,admin
Анхбаяр Мөнх,ankhbayar.m@example.com,24,Mongolia,developer
Zhanar Seitkali,zhanar.seitkali@example.org,35,Kazakhstan,analyst
Marco Bianchi,marco.bianchi@example.net,44,Italy,developer
Сарангэрэл Батсүх,sarangerel.b@example.com,38,Mongolia,manager
Chloe Martin,chloe.martin@example.org,22,France,intern
Daniel Okoye,daniel.okoye@example.net,40,Nigeria,tester
Ганбат Дашдорж,ganbat.d@example.com,67,Mongolia,admin
Emma Clarke,emma.clarke@example.org,27,Ireland,analyst
Jin-woo Park,jinwoo.park@example.net,32,South Korea,developer
Ундрах Цэрэндорж,undrakh.ts@example.com,23,Mongolia,intern
```

