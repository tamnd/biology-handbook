---
title: Đường cong của enzyme từ hai đồng hồ
source: content/F5-mathematical-models-in-biology/06-binding-and-enzymes/04-an-enzyme-curve-from-two-clocks.md
source_hash: "b18816be"
translator: agent:f5-ch06
reviewed_by: ""
---

Trong tế bào của men bánh mì có một enzyme tên là catalase. Nó tách hydrogen peroxide thành nước và oxygen. Một trung tâm hoạt động của nó có thể phá khoảng 278 000 phân tử trong một giây [@switala2002]. Đó là lúc nó làm nhanh nhất. Ở \qty{94}{mmol/L}, nó làm việc với một nửa tốc độ này. Một đường cong như vậy, có một điểm nửa và một tốc độ cao nhất, đến từ đâu?

## Trước hết tính bằng tay

Hãy lấy enzyme bịa ra ở mục trước. Mức của các cặp trông giống mức của liên kết, với một hằng số khác: $(50 + 10)/2 = 30$, tính bằng µmol/L. Mỗi enzyme đang bận làm ra 10 sản phẩm trong một giây, và có \qty{0.2}{µmol/L} enzyme.

| Cơ chất (µmol/L) | Phần đang bận | Cặp (µmol/L) | Tốc độ, 10 lần số cặp (µmol/L trong 1 s) |
| ---: | ---: | ---: | ---: |
| 10 | $10/(30 + 10) = 0.25$ | 0,05 | 0,5 |
| 30 | $30/(30 + 30) = 0.50$ | 0,10 | 1,0 |
| 90 | $90/(30 + 90) = 0.75$ | 0,15 | 1,5 |
| 300 | $300/(30 + 300) = 0.91$ | 0,18 | 1,8 |

Cơ chất gấp ba, từ 10 lên 30, làm tốc độ tăng gấp đôi. Từ 30 lên 90, nó chỉ thêm được một nửa.

## Rồi tính bằng chữ

::: derivation der:f5-06-mm (Từ hai đồng hồ tới một đường cong) {lean="none: algebra from the quasi-steady state; the error of the approximation is the open part"}
*Phần nhanh đang ở mức của nó.* Dòng vào bằng dòng ra:
$$ k_1 E S = (k_{-1} + k_2)\,C. $$

*Enzyme tự do là toàn bộ enzyme trừ các cặp.* Đặt $E = E_0 - C$, chia cho $k_1$, và cho phân số ấy một cái tên:
$$ (E_0 - C)\,S = K_\mathrm{M}\,C, \qquad K_\mathrm{M} = \frac{k_{-1} + k_2}{k_1}. $$

*Gom $C$ lại.* Nhân ra, rồi chuyển $C S$ sang phải:
$$ E_0 S = K_\mathrm{M} C + S\,C = (K_\mathrm{M} + S)\,C, \qquad\text{so}\qquad C = \frac{E_0 S}{K_\mathrm{M} + S}. $$

*Bước chậm làm ra sản phẩm.* Tốc độ là $v = k_2 C$. Nó lớn nhất khi toàn bộ enzyme đều bận, và tốc độ cao nhất ấy là $V_\mathrm{max} = k_2 E_0$. Vậy
$$ v = \frac{V_\mathrm{max}\,S}{K_\mathrm{M} + S}. $$ {#eq:f5-06-mm}
:::

Đây là [[michaelis-menten-equation>|phương trình Michaelis-Menten]], và $K_\mathrm{M}$ là [[michaelis-constant>|hằng số Michaelis]]. Tập M1 kể về enzyme và thí nghiệm năm 1913, khi người ta coi bước thứ nhất là đã cân bằng. Trạng thái tựa ổn định đòi hỏi ít hơn. George Briggs và J. B. S. Haldane đã dùng nó năm 1925 [@briggs1925]. Ở đây, phương trình là ví dụ cho một phương pháp: *tìm phần nhanh, đặt nó vào mức của nó, và giữ lại một phương trình chậm*.

Hãy kiểm tra đơn vị: 1/s chia cho L/(mol s) làm $K_\mathrm{M}$ thành một nồng độ. Hãy kiểm tra các giới hạn. Khi $S$ nhỏ, mẫu số gần bằng $K_\mathrm{M}$, nên $v \approx (V_\mathrm{max}/K_\mathrm{M})\,S$: cơ chất gấp đôi thì tốc độ gấp đôi. Khi $S$ lớn, tốc độ gần bằng $V_\mathrm{max}$ và không phụ thuộc vào $S$. Tại $S = K_\mathrm{M}$, nó bằng một nửa tốc độ cao nhất.

::: example ex:f5-06-catalase-weak (Catalase trong peroxide loãng)
Một trung tâm của catalase nấm men làm việc nhanh chừng nào ở \qty{10}{mmol/L} peroxide? Nó đạt $10/(94 + 10) = 0.096$ của tốc độ cao nhất. Vậy trong một giây, trung tâm này phá $278000 \times 0.096 = 26688$ phân tử, khoảng 27 000. Với peroxide đặc thì đừng tin công thức: ở đó một enzyme như vậy sớm mất hoạt tính [@switala2002], và điều này không có trong phương trình.
:::

## Một phương trình cho cả cuộc chạy

Đường cong cũng cho ta cả cuộc chạy, vì kho vơi đi đúng bằng phần mà enzyme lấy:

$$ \frac{\mathrm{d}S}{\mathrm{d}t} = -\frac{V_\mathrm{max}\,S}{K_\mathrm{M} + S}. $$ {#eq:f5-06-reduced}

Một chiếc máy tính bỏ túi có thể đi dọc theo nó bằng những bước năm giây. Từ 30, tốc độ là 1,00, nên sau 5 giây còn 25,0. Ở đó tốc độ là $2 \times 25/(30 + 25) = 0.91$, và sau 10 giây còn 20,5. Mô hình đầy đủ, với những bước nửa phần nghìn giây, cho 25,1 và 20,8. Đó là cái lợi của lối tắt: bạn bỏ đồng hồ nhanh đi và được phép bước những bước dài.

## Những gì đường cong không biết

Mô hình có ba hằng số tốc độ, còn đường cong có hai con số. Nhiều enzyme với $k_1$, $k_{-1}$ và $k_2$ khác nhau cho cùng một đường cong. Từ đường cong, bạn không lấy lại được ba hằng số ấy. Thông tin đã ra đi cùng với đồng hồ nhanh. Chương 14, Khớp mô hình với dữ liệu, gặp lại cái bẫy này.

Nói riêng, $K_\mathrm{M}$ không phải là độ mạnh của liên kết. Tách phân số ra thì nó là $k_{-1}/k_1 + k_2/k_1 = K_\mathrm{d} + k_2/k_1$. Vậy $K_\mathrm{M}$ không bao giờ nhỏ hơn $K_\mathrm{d}$. Hai số gần bằng nhau chỉ khi $k_2$ nhỏ so với $k_{-1}$, tức là khi phần lớn các cặp tan ra trước khi kịp phản ứng. Với enzyme của ta, $K_\mathrm{d} = 50/2 = 25$, còn $K_\mathrm{M} = 30$.

::: check chk:f5-06-same-curve
Hãy so @eq:f5-06-level với @eq:f5-06-mm. Những chữ nào đóng cùng một vai? Trong phương trình thứ hai có gì mới?
:::

::: check chk:f5-06-double-enzyme
Bạn cho vào bình một lượng enzyme gấp đôi. $V_\mathrm{max}$ thay đổi thế nào, và $K_\mathrm{M}$ thay đổi thế nào?
:::
