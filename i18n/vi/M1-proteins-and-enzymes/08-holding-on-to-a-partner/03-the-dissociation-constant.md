---
title: Hằng số phân li
source: content/M1-proteins-and-enzymes/08-holding-on-to-a-partner/03-the-dissociation-constant.md
source_hash: "6326971a"
translator: agent:m1-ch08
reviewed_by: ""
---

Trong hạt đậu lăng có một protein giữ đường. Nó giữ rất kém. Bạn cần khoảng \qty{4.3}{mmol/L} glucose, tức ba phần tư gam trong mỗi lít, thì một nửa số protein ấy mới đầy (đo ở \qty{19.5}{°C} và pH 6,9 [@schwarz1993]).

Myoglobin làm đầy một nửa số túi của nó bằng oxygen ở nồng độ chưa tới một phần nghìn mức đó. "Kém" và "tốt" là những từ nghèo nàn cho một khoảng cách như vậy. Mục này đưa cho bạn một con số.

## Đếm cái đến và cái đi

Viết P cho một protein có một túi, L cho ligand của nó, và PL cho hai thứ ở cùng nhau, gọi là *phức hợp*:

$$ \mathrm{P + L \rightleftharpoons PL}. $$

Dấu ngoặc vuông chỉ một nồng độ ở cân bằng. Vậy $[\mathrm{P}]$ là nồng độ protein có túi rỗng, $[\mathrm{L}]$ là nồng độ ligand tự do, và $[\mathrm{PL}]$ là nồng độ phức hợp. (Chữ $P$ nghiêng ở @sec:oxygen-in-red-meat là một áp suất.) Ở [[chemical-equilibrium|cân bằng hoá học]], ba đại lượng này buộc với nhau bằng một [[equilibrium-constant|hằng số cân bằng]], như ở Tập F2. Các nhà sinh học viết nó cho bước phức hợp rời ra, giống như với một acid nhả proton.

::: definition def:m1-08-dissociation-constant (Hằng số phân li) {lean="none: a term of chemistry, not a statement of mathematics"}
**Hằng số phân li** của một phức hợp là hằng số cân bằng của sự rời ra của nó,
$$ K_\mathrm{d} = \frac{[\mathrm{P}][\mathrm{L}]}{[\mathrm{PL}]}. $$
Nó là một nồng độ, với đơn vị \unit{mol/L}. Một $K_\mathrm{d}$ nhỏ nghĩa là ít ligand cũng đủ, tức là protein giữ chặt.
:::

Bằng lời: nhân hai thứ tự do với nhau, rồi chia cho cặp.

## Từ hằng số đến đường cong

Tỉ phần túi ở dạng PL là $Y = [\mathrm{PL}]/([\mathrm{P}] + [\mathrm{PL}])$. Định nghĩa cho $[\mathrm{PL}] = [\mathrm{P}][\mathrm{L}]/K_\mathrm{d}$. Thay vào, giản ước $[\mathrm{P}]$, rồi nhân cả tử và mẫu với $K_\mathrm{d}$:

$$ Y = \frac{[\mathrm{L}]}{K_\mathrm{d} + [\mathrm{L}]}. $$

Đây lại là đường cong của myoglobin, với một nồng độ ở chỗ của áp suất. Đặt $[\mathrm{L}] = K_\mathrm{d}$, bạn được một nửa. Vậy:

> hằng số phân li là nồng độ ligand tự do mà tại đó một nửa số túi đầy.

::: example ex:m1-08-ten-times (Gấp mười lần thì được gì)
Hãy đo ligand tự do bằng đơn vị $K_\mathrm{d}$. Với một phần mười của nó, $Y = 0.1/(1 + 0.1) = 0.091$. Với mười lần nó, $Y = 10/(1 + 10) = 0.909$. Với một trăm lần nó, $Y = 100/(1 + 100) = 0.990$.

Điều này trả lời tiên đoán thứ nhất của bạn. Từ điểm nửa, bạn tăng áp suất lên mười lần, và 91 trong 100 túi đầy, không phải tất cả.
:::

Hãy học thuộc ba điểm: 9 phần trăm ở một phần mười hằng số, 50 phần trăm ở đúng hằng số, 91 phần trăm ở mười lần hằng số. Với ba điểm ấy, bạn phác được đường cong của bất kì protein nào có một túi. @fig:m1-08-half-point cho thấy chúng trên hai loại trục. Ở bên phải, mỗi bước sang phải là gấp mười lần. Khi ấy một protein giữ chặt hơn và một protein giữ yếu hơn có cùng một đường cong, dịch sang bên, và không khác gì nữa.

::: figure fig:m1-08-half-point {fig=m1-08-half-point width=1 alt="Hai đồ thị của tỉ phần túi đầy, 0 đến 1. Hình a: ligand tự do từ 0 đến 12 lần hằng số trên một trục đều, với chấm ở 0,5 và 0,91. Hình b: một trục theo bậc mười, từ một phần trăm đến một nghìn. Hai đường cong cùng hình chữ S, một đường dịch sang phải. Các chấm đánh dấu 0,09, 0,5 và 0,91."}
Một túi, hai cách vẽ. (a) Ligand tự do trên một trục đều. (b) Ligand tự do trên một trục mà mỗi bước là một thừa số mười. Đường đứt nét thuộc về một protein có hằng số phân li lớn gấp 30 lần. Các đường cong được tính từ công thức.
:::

Công thức cũng cho ta một phép thử đối với lời khẳng định "chỉ có một túi". Để đi từ 10 đến 90 phần trăm, ligand tự do phải tăng từ $K_\mathrm{d}/9$ đến $9K_\mathrm{d}$, tức là $9 \times 9 = 81$ lần. Một protein cần ít hơn thế nhiều thì đang làm một việc khác. Hãy giữ điều này cho Chương 9.

## Luôn kèm một nhiệt độ

Việc giữ là một sự cân bằng. Các tiếp xúc trong túi hạ năng lượng xuống, nhưng ligand mất đi sự tự do được ở bất cứ đâu trong nước. Nhiệt làm lệch cán cân, thường là về phía thả ra. Với protein Puf4 của nấm men và một mẩu RNA ngắn, hằng số phân li là \qty{1.4}{pmol/L} ở \qty{0}{°C} và \qty{120}{pmol/L} ở \qty{25}{°C} [@jarmoskaite2020]. Đó là khoảng 86 lần cho 25 độ. pH và muối cũng có tác động. Vậy một $K_\mathrm{d}$ không kèm nhiệt độ và pH chỉ là nửa sự thật.

Hằng số này cho bạn biết ngay việc giữ đáng giá bao nhiêu [[gibbs-free-energy|năng lượng tự do Gibbs]]. Tập F2 có $\Delta G^\circ = -RT \ln K$. Với bước phức hợp hình thành, $K$ bằng một chia cho $K_\mathrm{d}$. Vậy $\Delta G^\circ$ bằng $RT$ nhân với logarit của $K_\mathrm{d}$, tính bằng \unit{mol/L}.

::: example ex:m1-08-worth-of-a-bond (Một liên kết hydrogen đáng giá bao nhiêu)
Ở \qty{20}{°C} và pH 7,0, myoglobin cá nhà táng đầy một nửa ở \qty{0.9}{µmol/L} oxygen. Khi alanine, valine hay leucine thế chỗ histidine 64, giá trị ấy trung bình vào khoảng \qty{50}{µmol/L} (cả hai tính từ [@birukou2010]).

*Tỉ số.* $50/0.9 = 56$. Protein đã đổi giữ yếu hơn 56 lần.

*Năng lượng.* Hiệu của hai năng lượng là $RT \ln 56$. Ở nhiệt độ này $RT$ là \qty{2.44}{kJ/mol}, và $2.44 \times \ln 56 = 9.8$. Vậy cái giữ yếu đi khoảng \qty{9.8}{kJ/mol}.

*So sánh.* Một liên kết cộng hoá trị đáng giá vài trăm. Nhưng lượng nhỏ này đã dời điểm nửa từ 0,9 lên 50.
:::

Mỗi thừa số mười trong $K_\mathrm{d}$ tốn cùng một năng lượng, $RT \ln 10$, khoảng \qty{5.7}{kJ/mol} ở \qty{25}{°C}. Vậy có thêm hay thiếu đi một liên kết hydrogen tốt có thể dời hằng số đi mười lần hoặc hơn.

## Áp suất hay nồng độ

Với một chất khí, bạn có thể cho $P_{50}$ hoặc $K_\mathrm{d}$, và [[henrys-law|định luật Henry]] đổi cái này thành cái kia. Với độ tan của oxygen trong các bảng của Sander [@sander2015], \qty{2.39}{mmHg} của myoglobin ngựa ở \qty{37}{°C} thành khoảng \qty{3.4}{µmol/L}. Con số này lớn hơn 0,9 trong ví dụ, nhưng đây là ngựa ở \qty{37}{°C}, còn kia là cá nhà táng ở \qty{20}{°C}.

::: check chk:m1-08-order-the-three
Ba protein giữ cùng một ligand với hằng số phân li \qty{2}{µmol/L}, \qty{50}{nmol/L} và \qty{1}{mmol/L}. Hãy xếp thứ tự, protein giữ chặt nhất đứng đầu. Ở \qty{2}{µmol/L} ligand tự do, mỗi protein đầy đến đâu?
:::

::: check chk:m1-08-half-a-fact
Một bài báo viết: "Protein gắn thuốc với hằng số phân li 10 nM." Hãy nêu ba điều bạn sẽ hỏi trước khi so sánh con số này với một bài báo khác.
:::
