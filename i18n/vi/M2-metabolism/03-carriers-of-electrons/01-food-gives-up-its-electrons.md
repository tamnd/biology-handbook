---
title: Thức ăn nhường electron của nó
source: content/M2-metabolism/03-carriers-of-electrons/01-food-gives-up-its-electrons.md
source_hash: "5269e36e"
translator: agent:m2-ch03
reviewed_by: ""
---

Một ngọn nến và một người đều dùng oxygen. Trước khi so sánh hai bên, hãy đo chúng.

::: estimate est:m2-03-candle-person (Bên nào lấy nhiều oxygen hơn, ngọn nến hay người?)
*Ngọn nến.* Một cây nến paraffin thẳng, dày khoảng hai xentimét, mất 0,105 gam sáp trong một phút [@hamins2005]. Hãy coi sáp là $\mathrm{C_{25}H_{52}}$, một cỡ trung bình trong các phân tử của paraffin. Một mol có khối lượng 353 gam, vậy 0,105 gam là 0,30 milimol. Đốt một mol cần 38 mol oxygen. Vậy ngọn nến lấy $0.30 \times 38 \approx 11$ milimol oxygen trong một phút.

*Người.* Một nhóm 769 người lớn đang nghỉ dùng trung bình 2,6 mililít oxygen cho mỗi kilôgam trong một phút [@byrne2005]. Với một người 65 kilôgam, đó là 169 mililít. Một mol khí chiếm khoảng 22,4 lít ở không độ, vậy đây là khoảng 7,5 milimol trong một phút.

*So sánh.* $11/7.5 \approx 1.5$. Một ngọn nến lấy khoảng một lần rưỡi lượng oxygen của một người đang nghỉ.
:::

Oxygen làm gì ở mỗi bên? Nó nhận electron. Ở F2 bạn đã học rằng sự cháy là một [[redox-reaction|phản ứng oxi hoá - khử]]: nhiên liệu cho electron, và oxygen nhận chúng. Vậy câu hỏi đúng cho một nhiên liệu là nó có bao nhiêu electron để cho.

## Đếm từng carbon một

[[oxidation-number|Số oxi hoá]] làm việc đếm. Trong carbon dioxide, carbon ở mức $+4$. Nó không còn electron nào để cho, nên đây là đáy của phép đếm. Trong methane nó ở mức $-4$. Muốn đi từ đó tới carbon dioxide nó phải nhường 8 electron, và không carbon nào cho được nhiều hơn.

Vậy ta có một quy tắc: **số electron mà một carbon có thể cho là 4 trừ đi số oxi hoá của nó.** Bạn thậm chí không cần số oxi hoá. Bắt đầu mỗi carbon với 4 electron. Cộng 1 cho mỗi hydrogen trên nó. Trừ 1 cho mỗi liên kết với oxygen hay nitrogen, và tính một liên kết đôi hai lần. Một liên kết với một carbon khác không đổi gì.

Hãy thử với một carbon ở giữa của glucose. Nó có một hydrogen, một liên kết với oxygen và hai liên kết với carbon: $4 + 1 - 1 = 4$. Một carbon ở giữa của một [[fatty-acid|acid béo]] có hai hydrogen và hai liên kết với carbon: $4 + 2 = 6$. @fig:m2-03-electron-axis đặt cả các phân tử lên một trục.

::: figure fig:m2-03-electron-axis {fig=m2-03-electron-axis width=1 alt="Bốn hàng chấm trên một trục từ 0 đến 8, số electron mà một carbon có thể cho. Carbon dioxide: một chấm ở 0. Glucose: một ở 3, bốn ở 4, một ở 5. Acid palmitic: một ở 1, mười bốn ở 6, một ở 7. Methane: một ở 8."}
Mỗi chấm là một nguyên tử carbon. Vị trí của nó trên trục là số electron mà nó có thể cho trên đường tới carbon dioxide. Các carbon của đường nằm ở giữa, và gần như mọi carbon của một acid béo nằm sát methane.
:::

Hãy nhìn hai hàng ở giữa. Sáu carbon của glucose cho 24 electron, trung bình mỗi carbon 4. Mười sáu carbon của acid palmitic cho 92, tức 5,75 mỗi carbon. Một carbon của đường đã mang oxygen, nên nó đi được nửa đường tới carbon dioxide trước khi bạn ăn nó. Một carbon của chất béo thì gần như chưa khởi hành.

::: check chk:m2-03-count-ethanol
Ethanol là $\mathrm{CH_3CH_2OH}$. Mỗi carbon trong hai carbon của nó cho được bao nhiêu electron? Nó gần đường hơn hay gần chất béo hơn?
:::

## Từ electron tới oxygen

Một phân tử oxygen nhận 4 electron và thành 2 phân tử nước. Vậy bạn có thể đi từ số electron tới lượng oxygen trong một bước, và đi từ công thức tới số electron.

::: proposition prop:m2-03-oxygen-from-formula (Lượng oxygen từ một công thức) {lean="none: a count of atoms in a balanced equation of chemistry, done in the proof"}
Cho một mol hợp chất $\mathrm{C}_c\mathrm{H}_h\mathrm{O}_o\mathrm{N}_n$ cháy hoàn toàn thành carbon dioxide và nước, còn nitrogen của nó rời đi ở dạng ammonia. Khi đó nó cho $4c + h - 2o - 3n$ mol electron, và nó cần $(4c + h - 2o - 3n)/4$ mol $\mathrm{O_2}$.
:::

::: proof
Hãy cân bằng các nguyên tử. $c$ carbon rời đi thành $c$ phân tử $\mathrm{CO_2}$. $n$ nitrogen rời đi thành $n$ phân tử $\mathrm{NH_3}$ và mang theo $3n$ hydrogen. $h - 3n$ hydrogen còn lại rời đi thành $(h - 3n)/2$ phân tử nước. Các sản phẩm giữ $2c + (h - 3n)/2$ nguyên tử oxygen. Hợp chất mang theo $o$ nguyên tử trong số đó, vậy $2c + (h - 3n)/2 - o$ nguyên tử đến từ không khí. Số phân tử bằng một nửa, tức $(4c + h - 3n - 2o)/4$. Mỗi phân tử $\mathrm{O_2}$ nhận 4 electron trên đường thành nước hay carbon dioxide, vì mỗi nguyên tử của nó đi từ 0 tới $-2$. Nhân với 4 là bạn có số electron.
:::

::: example ex:m2-03-palmitic-oxygen (Một mol acid palmitic)
Acid palmitic là $\mathrm{C_{16}H_{32}O_2}$.

*Electron.* $4 \times 16 + 32 - 2 \times 2 = 92$.

*Oxygen.* $92/4 = 23$ mol.

*Carbon dioxide.* 16 mol, mỗi carbon một phân tử.

*Tỉ số.* $16/23 \approx 0.70$ mol carbon dioxide cho mỗi mol oxygen.

Với glucose, các bước ấy cho 24 electron, 6 oxygen, 6 carbon dioxide và tỉ số 1,0.
:::

Vậy một cơ thể đốt chất béo thở ra ít carbon dioxide hơn, tính trên mỗi oxygen, so với một cơ thể đốt đường. Một máy đo ở miệng phân biệt được hai nhiên liệu mà không cần nhìn thức ăn. Bài thực hành của chương này, ở @sec:count-the-electrons-on-paper, đi tiếp ý này.

::: check chk:m2-03-ratio-reading
Một người đang nghỉ thở ra 0,78 mol carbon dioxide cho mỗi mol oxygen. Người ấy đốt nhiên liệu nào: đường, chất béo hay cả hai? Bạn đã bỏ sót điều gì trong câu trả lời?
:::

## Nhiệt đi theo electron

Hãy đốt các nhiên liệu khác nhau trong một [[calorimetry|nhiệt lượng kế]] và chia nhiệt cho số electron, chứ không chia cho khối lượng.

| Nhiên liệu | Nhiệt khi cháy, kJ/mol | Số electron của mỗi phân tử | Nhiệt cho mỗi mol electron, kJ |
| --- | --- | --- | --- |
| methane | 890 | 8 | 111 |
| glucose | 2 803 | 24 | 117 |
| acid palmitic | 9 978 | 92 | 108 |

Giá trị của glucose là giá trị ở F2 [@atkins2016]. Hai giá trị kia được đo trong nhiệt lượng kế [@nistwebbook; @swain1964]. Trong cả ba, nước cuối cùng ở thể lỏng. (Nếu nước ở thể khí, methane cho khoảng 800, giá trị mà F2 đã tính từ các liên kết.) Một mol acid palmitic cho lượng nhiệt gấp 3,6 lần một mol glucose. Nhưng mỗi mol electron cho gần như cùng một lượng: từ 108 đến 117 kilôjun. Trong cả ba trường hợp, electron dừng lại trên oxygen, và chúng đến từ những liên kết của carbon và hydrogen giữ chúng chặt gần như nhau.

Đó là lí do tập này đi theo electron. Hãy đếm số electron mà một thức ăn có thể cho, và bạn biết sự cháy của nó giải phóng được bao nhiêu năng lượng, sai không quá một phần mười.

Ngọn nến trao tất cả electron ấy cho oxygen ở một nơi, trong ngọn lửa. Một tế bào lấy chúng ra khỏi thức ăn từng đôi một, qua nhiều bước, và trong phần lớn các bước ấy không có oxygen nào ở gần. Kẻ nhận chúng là một phân tử nhỏ.
