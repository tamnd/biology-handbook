---
title: Ka và pKa
source: content/F2-chemistry-for-biology/14-acids-and-bases/06-ka-and-pka.md
source_hash: b10fec54
translator: agent:f2-ch14
reviewed_by: ""
---

Mục trước chia các acid thành hai đống, mạnh và yếu. Cách chia ấy quá thô. Trong các acid yếu, một số tách nhiều hơn số khác, và các khác biệt ấy quyết định máu giữ pH của nó ra sao và một loại thuốc đi qua cơ thể ra sao. Để xếp hạng các acid yếu ta cần một con số, không phải một đống. Con số ấy là hằng số cân bằng của phản ứng tách, và nó có một tên riêng.

## Hằng số phân li acid đo một acid tách đến đâu

Một acid yếu trong nước nằm ở thế cân bằng, nên nó có một [[equilibrium-constant]]. Với acid tổng quát $\mathrm{HA}$,
$$ \mathrm{HA} + \mathrm{H_2O} \rightleftharpoons \mathrm{H_3O^+} + \mathrm{A^-}, $$
hằng số được viết với nước để ra ngoài, như dung môi tinh khiết, theo quy tắc của Chương 13:
$$ K_\mathrm{a} = \frac{[\mathrm{H^+}]\,[\mathrm{A^-}]}{[\mathrm{HA}]}. $$
Đây là hằng số phân li acid. Một $K_\mathrm{a}$ lớn nghĩa là tử số của phân số lớn: nhiều ion, ít acid nguyên vẹn, nên acid tách xa. Một $K_\mathrm{a}$ nhỏ nghĩa là ngược lại. Acetic acid có $K_\mathrm{a} = 1.8 \times 10^{-5}$, một con số nhỏ khớp với sự tách yếu của nó [@flowers2019].

::: definition def:f2-14-ka (Hằng số phân li acid) {lean="none: một thuật ngữ hoá học, không phải một phát biểu toán học"}
**Hằng số phân li acid** $K_\mathrm{a}$ của một acid $\mathrm{HA}$ là hằng số cân bằng của sự tách của nó trong nước, $K_\mathrm{a} = [\mathrm{H^+}][\mathrm{A^-}] / [\mathrm{HA}]$. Một $K_\mathrm{a}$ lớn hơn nghĩa là acid tách xa hơn và là acid mạnh hơn. Hằng số tương ứng cho một base là hằng số phân li base $K_\mathrm{b}$.
:::

## pKa đặt hằng số lên một thang dễ đọc

Các giá trị của $K_\mathrm{a}$ rất nhỏ và trải nhiều luỹ thừa của mười, đúng cái phiền mà pH đã giải cho ion hydrogen. Cùng một cách sửa có tác dụng. Lấy logarithm âm:
$$ \mathrm{p}K_\mathrm{a} = -\log_{10} K_\mathrm{a}. $$
Acetic acid, với $K_\mathrm{a} = 1.8 \times 10^{-5}$, có $\mathrm{p}K_\mathrm{a} = 4.7$. Giờ dấu trừ lật chiều nghĩa, nên hãy đọc nó cẩn thận. Một $\mathrm{p}K_\mathrm{a}$ nhỏ nghĩa là một $K_\mathrm{a}$ lớn và một acid mạnh hơn. Một $\mathrm{p}K_\mathrm{a}$ lớn nghĩa là một acid yếu hơn. Một acid mạnh có $\mathrm{p}K_\mathrm{a}$ dưới không.

::: definition def:f2-14-pka (pKa) {lean="none: một thuật ngữ hoá học, không phải một phát biểu toán học"}
**pKa** của một acid là logarithm âm cơ số mười của hằng số phân li acid của nó, $\mathrm{p}K_\mathrm{a} = -\log_{10} K_\mathrm{a}$. Một pKa thấp hơn đánh dấu một acid mạnh hơn, tách xa hơn. pKa của một acid bằng pH mà tại đó acid bị tách một nửa, nên nó là nhãn tự nhiên cho nơi một acid chuyển đổi.
:::

## Điểm nửa đọc pKa thẳng từ một phép chuẩn độ

Thêm một base mạnh vào một acid yếu từng chút một, và ghi lại pH sau mỗi lần thêm. Đồ thị của pH theo base đã thêm là một đường chuẩn độ, vẽ trong @fig:f2-14-titration. Nó leo chậm, rồi dốc đứng qua điểm mà base khớp đúng với acid, rồi lại chậm. Đặc điểm hữu ích là điểm nửa, nơi một nửa acid đã bị biến thành base liên hợp của nó. Ở đó $[\mathrm{HA}] = [\mathrm{A^-}]$, nên trong biểu thức của $K_\mathrm{a}$ hai số này triệt tiêu và $K_\mathrm{a} = [\mathrm{H^+}]$, nghĩa là
$$ \mathrm{pH} = \mathrm{p}K_\mathrm{a} \quad \text{ở điểm nửa.} $$
Vậy bạn có thể đọc pKa của một acid yếu thẳng từ đồ thị. Điểm nửa này cũng là phần phẳng nhất, ổn định nhất của đường cong, và @sec:acids-and-bases-of-life cho thấy vì sao các hệ sống làm việc ở đó.

::: figure fig:f2-14-titration {fig=f2-14-titration width=0.9 alt="Một đường chuẩn độ với thể tích base mạnh đã thêm trên trục ngang và pH trên trục dọc, chạy từ khoảng pH 3 lên khoảng pH 11. Đường cong lên nhẹ, rồi dốc đứng qua một điểm đánh dấu điểm tương đương gần pH 8 đến 9, rồi lại nhẹ. Một điểm ở giữa đường tới điểm tương đương được đánh dấu điểm nửa, với một đường gạch ngang nằm ngang từ nó tới trục pH cho thấy pH bằng pKa. Một chú thích ghi ở điểm nửa một nửa acid bị tách, nên pH bằng pKa."}
Một acid yếu được chuẩn độ với một base mạnh. Đường cong nhẹ ở hai đầu và dốc đứng qua điểm tương đương, nơi base khớp đúng với acid. Ở điểm nửa, nửa đường tới điểm tương đương, đúng một nửa acid bị tách, nên pH bằng pKa và có thể đọc thẳng từ trục.
:::

::: example ex:f2-14-ka-to-pka (Từ Ka sang pKa và ngược lại)
Một acid có $K_\mathrm{a} = 1.0 \times 10^{-4}$. Tìm pKa của nó. Một acid thứ hai có pKa là 9,2. Acid nào là acid mạnh hơn?

Với acid thứ nhất, $K_\mathrm{a} = 1.0 \times 10^{-4}$ là mười luỹ thừa $-4$, nên pKa của nó là 4,0. Acid thứ hai có pKa là 9,2. Acid thứ nhất có pKa thấp hơn, nên nó tách xa hơn và là acid mạnh hơn. Điểm nửa của nó cũng nằm ở một pH thấp hơn, ở 4,0 so với 9,2.
:::

::: check chk:f2-14-ka-sense
Acid A có $K_\mathrm{a} = 1 \times 10^{-3}$ và acid B có $K_\mathrm{a} = 1 \times 10^{-6}$. Acid nào tách xa hơn? Acid nào có pKa thấp hơn?
:::

::: check chk:f2-14-half-point
Ở điểm nửa của một phép chuẩn độ acid yếu, vì sao pH bằng pKa? Bắt đầu từ biểu thức của $K_\mathrm{a}$.
:::

::: check chk:f2-14-pka-order
Ba acid có các giá trị pKa là 2,1, 4,7 và 9,9. Hãy xếp chúng theo thứ tự từ acid mạnh nhất tới yếu nhất.
:::
