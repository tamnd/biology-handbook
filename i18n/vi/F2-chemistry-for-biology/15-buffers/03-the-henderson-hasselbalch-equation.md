---
title: Phương trình Henderson-Hasselbalch
source: content/F2-chemistry-for-biology/15-buffers/03-the-henderson-hasselbalch-equation.md
source_hash: aeac1be9
translator: agent:f2-ch15
reviewed_by: ""
---

Cho tới giờ câu chuyện mới ở bằng lời: cặp đối tác giữ pH, và pH đi theo tỉ lệ của hai đối tác. Giờ ta đặt một con số lên nó. Kết quả là một phương trình ngắn cho pH của bất kì dung dịch đệm nào từ hai thứ: độ mạnh của acid yếu của nó, và tỉ lệ base trên acid trong hỗn hợp. Nó là phương trình được dùng nhiều nhất trong tất cả hoá học acid-base thực hành.

Bắt đầu từ cân bằng của acid yếu, từ Chương 14. Acid yếu $\mathrm{HA}$ nằm trong cân bằng
$$ \mathrm{HA} \rightleftharpoons \mathrm{H^+} + \mathrm{A^-}, $$
với một hằng số cân bằng đo nó nhả một ion hydrogen dễ dàng ra sao. Với một acid, hằng số này viết là $K_\mathrm{a}$, hằng số phân li acid:
$$ K_\mathrm{a} = \frac{[\mathrm{H^+}]\,[\mathrm{A^-}]}{[\mathrm{HA}]}. $$
Một $K_\mathrm{a}$ nhỏ nghĩa là một acid yếu, một acid giữ phần lớn ion hydrogen của nó. Như ở Chương 14, ta lấy logarit âm của nó và gọi là $\mathrm{p}K_\mathrm{a} = -\log_{10} K_\mathrm{a}$, nên một acid yếu có một $\mathrm{p}K_\mathrm{a}$ lớn.

Giờ sắp xếp lại hằng số để đặt các ion hydrogen ra riêng:
$$ [\mathrm{H^+}] = K_\mathrm{a}\,\frac{[\mathrm{HA}]}{[\mathrm{A^-}]}. $$
Điều này đã kể toàn bộ câu chuyện ở dạng thô. Các ion hydrogen, và cùng đó là độ acid, được đặt bởi độ mạnh acid $K_\mathrm{a}$ nhân với tỉ lệ acid trên base. Lấy logarit âm của cả hai vế, và dùng $\mathrm{pH} = -\log_{10}[\mathrm{H^+}]$. Tích trở thành một tổng, và tỉ lệ lật lại khi logarit của nó đổi dấu:
$$ \mathrm{pH} = \mathrm{p}K_\mathrm{a} + \log_{10}\frac{[\mathrm{A^-}]}{[\mathrm{HA}]}. $$
Đây là phương trình ta muốn.

::: definition def:f2-15-henderson-hasselbalch (Phương trình Henderson-Hasselbalch) {lean="none: một thuật ngữ hoá học, không phải một phát biểu toán học"}
Với một dung dịch đệm gồm một acid yếu $\mathrm{HA}$ và base liên hợp $\mathrm{A^-}$ của nó, **phương trình Henderson-Hasselbalch** cho pH:
$$ \mathrm{pH} = \mathrm{p}K_\mathrm{a} + \log_{10}\frac{[\mathrm{A^-}]}{[\mathrm{HA}]}. $$ {#eq:f2-15-hh}
Ở đây $\mathrm{p}K_\mathrm{a} = -\log_{10} K_\mathrm{a}$ đo độ mạnh của acid yếu, và $[\mathrm{A^-}]/[\mathrm{HA}]$ là tỉ lệ base trên acid trong hỗn hợp. pH của một dung dịch đệm chỉ phụ thuộc vào hai thứ này, không phụ thuộc vào dung dịch đệm được pha trong bao nhiêu nước.
:::

Đọc @eq:f2-15-hh ở ba tỉ lệ, vẽ trong @fig:f2-15-henderson-hasselbalch.

- Khi base bằng acid, $[\mathrm{A^-}] = [\mathrm{HA}]$, tỉ lệ là 1 và logarit của nó là 0. Nên $\mathrm{pH} = \mathrm{p}K_\mathrm{a}$. Dung dịch đệm nửa đầy nằm đúng ngay ở pKa của acid của nó.
- Khi base gấp mười lần acid, tỉ lệ là 10 và logarit của nó là 1. Nên $\mathrm{pH} = \mathrm{p}K_\mathrm{a} + 1$, base hơn một bậc.
- Khi acid gấp mười lần base, tỉ lệ là một phần mười và logarit của nó là trừ 1. Nên $\mathrm{pH} = \mathrm{p}K_\mathrm{a} - 1$, acid hơn một bậc.

::: figure fig:f2-15-henderson-hasselbalch {fig=f2-15-henderson-hasselbalch width=0.85 alt="Một đồ thị với thang pH thẳng đứng, điểm pKa đánh dấu ở giữa, và tỉ phần là base dọc đáy. Ba hỗn hợp vẽ bên cạnh nó. Ở giữa, nơi base bằng acid theo tỉ lệ một trên một, pH bằng pKa. Lên một bậc, nơi base gấp mười lần acid theo tỉ lệ mười trên một, pH là pKa cộng một. Xuống một bậc, nơi acid gấp mười lần base theo tỉ lệ một trên mười, pH là pKa trừ một. Một đường cong nối tỉ phần với pH, thoai thoải gần giữa và dốc ở hai đầu."}
Phương trình Henderson-Hasselbalch đọc trên một thang. Khi hai đối tác bằng nhau, pH bằng pKa của acid. Một lượng base gấp mười lần nâng pH lên một bậc; một lượng acid gấp mười lần hạ nó xuống một bậc. Vì pH đi theo logarit của tỉ lệ, một thay đổi lớn trong tỉ lệ chỉ cho một thay đổi nhỏ trong pH. Chính sự thoai thoải đó làm cho một dung dịch đệm ổn định.
:::

Điểm cuối cùng quan trọng nhất với một dung dịch đệm. pH đi theo logarit của tỉ lệ, không phải chính tỉ lệ. Để nhích pH một bậc trọn vẹn bạn phải thay đổi tỉ lệ một thừa số mười. Nên một lượng acid đổ vào, chỉ thay đổi tỉ lệ một chút, hầu như không thay đổi pH. Hãy làm một trường hợp để thấy bước nhích nhỏ đến đâu.

::: example ex:f2-15-acetate (pH của một dung dịch đệm acetate)
Acid acetic có $\mathrm{p}K_\mathrm{a} = 4.76$ [@flowers2019]. Bạn làm một dung dịch đệm với ion acetate ở $[\mathrm{A^-}] = \qty{0.050}{mol/L}$ và acid acetic ở $[\mathrm{HA}] = \qty{0.100}{mol/L}$. Tỉ lệ base trên acid là
$$ \frac{[\mathrm{A^-}]}{[\mathrm{HA}]} = \frac{0.050}{0.100} = 0.50. $$
Đặt nó vào @eq:f2-15-hh, với $\log_{10} 0.50 = -0.30$:
$$ \mathrm{pH} = 4.76 + \log_{10} 0.50 = 4.76 - 0.30 = 4.46. $$
Vậy dung dịch đệm này giữ pH 4,46. Để nâng nó lên pKa là 4,76 bạn sẽ thêm base cho tới khi hai đối tác bằng nhau. Để nâng nó lên một bậc trọn vẹn trên pKa, tới 5,76, bạn sẽ cần base gấp mười lần acid.
:::

Một chút lịch sử. Lawrence Henderson đạt tới hệ thức này năm 1908, khi làm việc với acid carbonic của máu, dù ông viết nó theo các ion hydrogen, không phải pH [@henderson1908]. Thang pH khi đó còn mới; Soren Sorensen đã đặt nó ra chỉ vài năm trước đó. Năm 1916 Karl Hasselbalch viết lại hệ thức của Henderson ở dạng logarit bên trên, với pH ở bên trái, đó là lý do ta ghép hai cái tên [@hasselbalch1916]. Phương trình họ đưa ra vẫn là công cụ đầu tiên mà một nhà hoá học hay một nhà sinh lí học với tới khi một pH phải được giữ.

::: check chk:f2-15-equal-pair
Một dung dịch đệm giữ acid yếu và base liên hợp của nó với lượng bằng nhau. Dùng @eq:f2-15-hh, pH của nó bằng bao nhiêu theo pKa? Vì sao?
:::

::: check chk:f2-15-ratio-ten
Một dung dịch đệm được làm sao cho base liên hợp gấp mười lần acid yếu. Acid của nó có $\mathrm{p}K_\mathrm{a} = 7.2$. Hãy tìm pH.
:::

::: check chk:f2-15-which-stronger
Dung dịch đệm A dùng một acid có $\mathrm{p}K_\mathrm{a} = 4.8$ và dung dịch đệm B một acid có $\mathrm{p}K_\mathrm{a} = 9.2$, mỗi cái với các đối tác của nó lượng bằng nhau. Dung dịch đệm nào giữ pH acid hơn, và mỗi pH là bao nhiêu?
:::
