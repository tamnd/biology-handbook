---
title: Định luật của trạng thái ổn định
source: content/M1-proteins-and-enzymes/11-measuring-speed/03-speed-law-of-the-steady-state.md
source_hash: "49faff07"
translator: agent:m1-ch11
reviewed_by: ""
---

Hãy rút nút bồn rửa và mở vòi. Nước dâng lên vài giây rồi đứng yên. Đó không phải vẫn là nước cũ: nước chảy vào và chảy ra suốt. Nhưng nước đứng càng cao thì chảy ra càng nhanh, và ở một độ cao nào đó, lượng ra bằng lượng vào. Từ lúc ấy mực nước giữ nguyên.

Phức chất của enzyme và cơ chất cư xử như nước trong bồn. Từ một ý này bạn có được cả định luật.

## Bốn việc xảy ra

@fig:m1-11-one-round đi theo một enzyme.

::: mechanism mech:m1-11-one-round (Các vòng của một enzyme)
1. Một enzyme tự do và một cơ chất trôi trong nước và va vào nhau. Nếu cơ chất gặp trung tâm hoạt động đúng chiều, một phức chất hình thành. Bên nào nhiều hơn thì việc này cũng xảy ra thường hơn.
2. Phức chất giữ nhau bằng những chỗ tiếp xúc yếu. Trong chốc lát không có gì khác xảy ra.
3. Ở một số phức chất, các chỗ tiếp xúc buông ra trước khi có gì phản ứng. Cơ chất rời đi như lúc nó đến.
4. Ở những phức chất khác, cơ chất phản ứng. Sản phẩm rời đi, và enzyme rảnh cho vòng tiếp theo.

::: figure fig:m1-11-one-round {fig=m1-11-one-round width=1 alt="Bốn khung với một enzyme màu mận có một khía. Ở a, một cơ chất màu lam gồm hai vòng đi tới phía khía, với k chỉ số 1. Ở b, nó ngồi trong khía. Ở c, cơ chất nguyên vẹn lại rời đi, với k chỉ số âm 1. Ở d, hai vòng rời đi riêng rẽ, với k chỉ số 2."}
Một vòng. Enzyme màu mận và cơ chất màu lam. Phức chất ở (b) có hai lối ra: trở lại (c), hoặc đi tiếp tới sản phẩm (d). Các chữ là hằng số tốc độ của ba bước. Đây là hình vẽ, không đúng tỉ lệ.
:::
:::

Mỗi bước có một [[rate-constant|hằng số tốc độ]]. Bước 1 có $k_1$, và tốc độ của nó bằng $k_1$ nhân enzyme tự do nhân cơ chất. Bước 3 có $k_{-1}$ và bước 4 có $k_2$. Cả hai bắt đầu từ phức chất, nên cả hai tốc độ bằng một hằng số nhân với phức chất. Bước đi ngược từ sản phẩm về phức chất được bỏ qua. Trong những phút đầu hầu như chưa có sản phẩm.

## Mực đứng yên

Trộn enzyme và cơ chất ở thời điểm không. Chưa có phức chất nào, nên nó chỉ có thể hình thành. Chẳng bao lâu nó nhiều hơn, nên cũng rời ra nhiều hơn. Sau một thời gian ngắn, trong mỗi giây có bao nhiêu phức chất được tạo thành thì bấy nhiêu rời ra. Đó là *trạng thái ổn định*. George Briggs và J. B. S. Haldane đưa nó vào lí thuyết enzyme năm 1925 [@briggs1925]. Michaelis và Menten đã giả định một điều hẹp hơn: cơ chất đến và đi thường xuyên tới mức phản ứng hầu như không làm lệch cân bằng.

@fig:m1-11-flat-complex cho thấy điều đó với những con số bịa ra. Phức chất leo lên mực của nó trong vài phần trăm giây. Rồi nó gần như nằm ngang trong nhiều giây, trong khi cơ chất giảm và sản phẩm tăng.

::: figure fig:m1-11-flat-complex {fig=m1-11-flat-complex width=1 alt="Hai đồ thị tính từ những con số bịa ra. Trái, một phần mười giây đầu: phức chất tăng và nằm ngang ở 0,83 micromol mỗi lít sau khoảng 0,04 giây. Phải, 20 giây đầu: cơ chất giảm từ 100 xuống 26 và sản phẩm tăng từ 0 lên 73 micromol mỗi lít, trong khi phức chất, vẽ phóng to một trăm lần, giảm chậm."}
Trạng thái ổn định, tính từ ba tốc độ với những con số bịa ra. Bình có \qty{1}{µmol/L} enzyme và \qty{100}{µmol/L} cơ chất. $k_1$ là 1 cho mỗi µmol/L trong một giây, $k_{-1}$ là 15 và $k_2$ là 5 mỗi giây. Trái: một phần mười giây đầu. Phải: hai mươi giây tiếp theo. Ở đó phức chất được vẽ lớn gấp một trăm lần.
:::

Mực ấy không cố định mãi mãi. Khi cơ chất cạn, nó hạ xuống từ từ. "Ổn định" nghĩa là nó thay đổi chậm hơn nhiều so với nhịp các phức chất đến và đi. Muốn thế, cơ chất phải nhiều hơn enzyme rất nhiều, để việc lấp đầy enzyme hầu như không tiêu tốn cơ chất.

## Từ mực nước tới định luật

::: derivation der:m1-11-rate-law (Định luật tốc độ từ trạng thái ổn định) {lean="none: algebra with the rate constants of a chemical picture; its half point is a proposition of its own"}
Viết $E_0$ cho toàn bộ enzyme, cả tự do lẫn bận, và dấu ngoặc vuông cho nồng độ.

*Tạo ra bằng mất đi.* Trong một giây có $k_1[\text{E}][\text{S}]$ phức chất được tạo ra, và $(k_{-1} + k_2)[\text{ES}]$ mất đi. Ở trạng thái ổn định hai số ấy bằng nhau. Đưa các hằng số tốc độ về một vế:

$$ \frac{[\text{E}][\text{S}]}{[\text{ES}]} = \frac{k_{-1} + k_2}{k_1} = K_\mathrm{M}. $$ {#eq:m1-11-km}

Ba hằng số gộp lại thành một, và ta cho nó một tên riêng, $K_\mathrm{M}$. Nó là một nồng độ.

*Tự do bằng tất cả trừ bận.* Thay $[\text{E}] = E_0 - [\text{ES}]$ vào phương trình và nhân với $[\text{ES}]$. Ta được $(E_0 - [\text{ES}])[\text{S}] = K_\mathrm{M}[\text{ES}]$, và do đó

$$ [\text{ES}] = E_0\,\frac{[\text{S}]}{K_\mathrm{M} + [\text{S}]}. $$

*Tốc độ.* Sản phẩm xuất hiện với tốc độ $v = k_2[\text{ES}]$. Tốc độ lớn nhất có khi toàn bộ enzyme đều bận, $V_\mathrm{max} = k_2 E_0$. Vậy

$$ v = \frac{V_\mathrm{max}\,[\text{S}]}{K_\mathrm{M} + [\text{S}]}. $$ {#eq:m1-11-rate-law}
:::

::: law law:m1-11-michaelis-menten (Phương trình Michaelis-Menten) {evidence=lab:m1-11-table-of-1913 lean="none: an empirical law of biochemistry; its half point is a proposition of its own"}
**Phương trình Michaelis-Menten** nói rằng tốc độ ban đầu của một phản ứng enzyme bằng tốc độ cực đại nhân với phần $[\text{S}]/(K_\mathrm{M} + [\text{S}])$, trong đó $[\text{S}]$ là nồng độ cơ chất. Nó đúng cho một enzyme có một loại trung tâm hoạt động, ở nhiệt độ và pH cố định, khi cơ chất nhiều hơn enzyme rất nhiều và chưa có sản phẩm.
:::

Nói bằng lời: tốc độ bằng tốc độ cực đại nhân với phần enzyme đang bận. Nếu nó trông giống đường cong liên kết của Chương 8, Giữ lấy nhau, thì đó không phải là tình cờ. Cả hai đều đếm những cái túi đã đầy.

::: example ex:m1-11-one-point (Thử định luật trên một bình)
Với thí nghiệm thứ hai của năm 1913, các giá trị tốt nhất là $V_\mathrm{max}$ = 0,0801 độ mỗi phút và $K_\mathrm{M}$ = \qty{17.8}{mmol/L}. Mục 6 chỉ cách tìm ra chúng. Bình có \qty{48}{mmol/L} phải cho bao nhiêu?

*Bước 1. Phần đang bận.* $48/(17.8 + 48) = 0.729$.

*Bước 2. Nhân với tốc độ cực đại.* $0.0801 \times 0.729 = 0.0584$ độ mỗi phút.

*Bước 3. So sánh.* Bài báo có 0,0583. Một điểm chưa phải là phép thử. Bảy điểm trên một đường cong với hai hằng số là phép thử tốt hơn.
:::

## Đã có ai nhìn thấy phức chất chưa?

Suốt ba mươi năm, ES là một chữ trên giấy. Các tốc độ khớp với định luật, nhưng những ý khác cũng có thể cho một đường cong đi ngang. Rồi có người theo dõi được phức chất đến và đi.

::: evidence ev:m1-11-coloured-complex (Có phức chất không, và nó có làm như định luật nói không?)
*Câu hỏi.* Một enzyme có tạo phức chất với cơ chất của nó không, và các hằng số tốc độ của phức chất ấy có ghép lại thành $K_\mathrm{M}$ đo được không?

*Phương pháp.* Peroxidase là một enzyme thực vật màu nâu có một nguyên tử sắt. Nó nhận hydrogen peroxide làm cơ chất và đổi màu khi hai bên kết hợp. Năm 1943 Britton Chance theo dõi màu này trong những khoảnh khắc đầu sau khi trộn, ở khoảng \qty{25}{°C}. Từ lúc màu lên và lúc màu xuống có được hằng số tốc độ của các bước [@chance1943].

*Đối chứng.* $K_\mathrm{M}$ được tìm bằng ba cách không dựa vào nhau. Một cách là diễn biến của phức chất theo thời gian, một cách là mực của nó ở trạng thái ổn định, và một cách là sự xuất hiện của sản phẩm cuối.

*Kết quả.* Phức chất hình thành với hằng số tốc độ $1.2 \times 10^{7}$ lít mỗi mol trong một giây, sai số khoảng một phần ba. Nó rời ra 4 đến 5 lần trong một giây. Ba giá trị của $K_\mathrm{M}$ là 0,44, 0,41 và \qty{0.50}{µmol/L}.

*Loại trừ.* Ý cho rằng phức chất chỉ là một cách nói. Nó là một chất có màu, và nó đến và đi nhanh đúng như lí thuyết đòi hỏi.

*Còn bỏ ngỏ.* Đây là một enzyme. Nhiều enzyme đi qua vài phức chất trong một vòng, và khi đó $k_2$ thay cho nhiều hơn một bước.
:::

::: simulation sim:m1-11-mm (Một enzyme làm việc, từng giây một) {sim=mm}
Chương trình `mm` theo dõi enzyme tự do, cơ chất, phức chất và sản phẩm theo thời gian, và nó không dùng định luật Michaelis và Menten. Các con số là tự đặt ra: 1 µM enzyme, 100 µM cơ chất, $K_\mathrm{M} = 20$ µM và $V_\mathrm{max} = 5$ µM/s. Nó ghi diễn biến vào `sims/M1/mm/out/`. Phức chất đạt đỉnh sau 0,08 giây. Khi ấy tốc độ là 4,16 µM/s, còn định luật cho 4,17. Một nửa sản phẩm đã có sau 12,8 giây. Khi enzyme nhiều bằng cơ chất, mỗi thứ 20 µM, tốc độ là 35 phần trăm của $V_\mathrm{max}$, còn định luật nói 50 phần trăm. Vậy định luật cần lượng enzyme ít hơn nhiều so với cơ chất, hoặc ít hơn nhiều so với $K_\mathrm{M}$.

*Điều nó bỏ qua.* Sản phẩm không thể quay ngược lại, và nó không chặn enzyme. Enzyme không bao giờ mỏi, nhiệt độ và pH giữ nguyên. Các lượng lớn đến mức ngẫu nhiên không còn đáng kể.

*Điều nên thay đổi.* Trong thư mục `sims`, hãy chạy `go run ./M1/mm -substrate 20`. Bây giờ cơ chất bằng $K_\mathrm{M}$, và tốc độ là 2,45 µM/s, gần một nửa của $V_\mathrm{max}$. Sau đó hãy chạy với `-enzyme 2`. Trước hết hãy nói cái nào sẽ đổi, $K_\mathrm{M}$ hay $V_\mathrm{max}$.
:::

::: check chk:m1-11-sink
Trong bồn rửa, cái gì đóng vai cơ chất đang đến, phức chất, và hai lối ra? Điều gì xảy ra với mực nước khi bạn mở vòi to hơn?
:::

::: check chk:m1-11-two-shares
Một enzyme có $K_\mathrm{M}$ là \qty{2}{mmol/L}. Phần enzyme đang bận là bao nhiêu ở \qty{1}{mmol/L} cơ chất, và ở \qty{6}{mmol/L}?
:::
