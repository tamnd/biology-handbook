---
title: Số lượng kì vọng
source: content/G1-genetics/03-chance-and-evidence/02-expected-numbers.md
source_hash: 4538c44a
translator: agent:g1-c1-03
reviewed_by: ""
---

Một tỉ lệ là một phát biểu về các cơ hội, còn một số đếm là một tập các số nguyên. Để so sánh hai thứ bạn phải đưa chúng về cùng một dạng. Cách dễ là chuyển tỉ lệ sang số đếm. Giả sử một phép lai nên cho ba hạt trơn cho mỗi một hạt nhăn, và một cây mang tất cả 7,324 hạt. Bạn nên mong đợi bao nhiêu hạt trơn và bao nhiêu hạt nhăn? Câu trả lời là tỉ lệ áp lên tổng số, và nó là điều đầu tiên cần tính trước mọi phép kiểm định.

Một tỉ lệ như ba trên một chia đời con thành các phần. Ba trên một có tất cả bốn phần: ba phần trơn, một phần nhăn. Vậy một phân số $3/4$ của hạt nên trơn và $1/4$ nhăn. Các phân số này là những cơ hội từ @sec:two-rules-of-chance, đọc như các phần chia của một số đếm lớn. Nhân mỗi phân số với tổng số và bạn có số lượng của mỗi loại mà tỉ lệ tiên đoán. Con số đó có một cái tên.

::: definition def:expected-number (Số lượng kì vọng)
**Số lượng kì vọng** của một lớp đời con là tổng số đếm nhân với phân số của đời con mà tỉ lệ dành cho lớp đó:
$$ E = N \times p, $$
trong đó $N$ là tổng số lượng đếm được và $p$ là phân số, giữa 0 và 1, mà tỉ lệ gán cho lớp đó. Các số lượng kì vọng của tất cả các lớp cộng lại bằng $N$.
:::

Số lượng kì vọng hầu như không bao giờ là một số nguyên, và điều đó là đúng. Nó không phải là một tiên đoán rằng bạn sẽ đếm được đúng chừng ấy hạt. Nó là trung bình dài hạn: con số bạn sẽ tiến đến nếu cùng một phép lai được lặp lại không ngừng. Một số đếm đơn lẻ trải quanh nó. Hãy giữ các số lượng kì vọng ở một hoặc hai chữ số thập phân, và đừng làm tròn chúng thành số hạt nguyên, vì phép kiểm định trong @sec:when-does-a-count-fit dùng chúng như chúng vốn có.

::: example ex:g1-03-expected-monohybrid (Số lượng kì vọng cho một phép lai ba trên một)
Mendel đếm được 7,324 hạt từ các cây lai tự thụ và đọc tỉ lệ là ba hạt trơn trên một hạt nhăn [@mendel1866]. Ba trên một tiên đoán những con số nào?

Ba trên một có bốn phần, nên hạt trơn lấy phân số $3/4$ và hạt nhăn lấy $1/4$. Với $N = 7{,}324$,
$$ 7{,}324 \times \tfrac{3}{4} = 5{,}493 \quad\text{round}, $$
$$ 7{,}324 \times \tfrac{1}{4} = 1{,}831 \quad\text{wrinkled}. $$
Hai số lượng kì vọng cộng lại thành $5{,}493 + 1{,}831 = 7{,}324$, cả số đếm, như chúng phải thế. Số đếm thực của Mendel là 5,474 hạt trơn và 1,850 hạt nhăn, gần những con số này nhưng không bằng chúng.
:::

Cùng phương pháp đó dùng được cho bất kì tỉ lệ nào, dù nó có bao nhiêu lớp. Một phép lai hai gene cho bốn lớp của khuôn mẫu 9 : 3 : 3 : 1, đến từ sự phân li độc lập của hai gene (Th27, Chương 2). Ở đây tỉ lệ có $9 + 3 + 3 + 1 = 16$ phần, nên các phân số là $9/16$, $3/16$, $3/16$ và $1/16$. Nhân mỗi phân số với tổng số và bạn có bốn số lượng kì vọng.

::: example ex:g1-03-expected-dihybrid (Số lượng kì vọng cho một phép lai chín trên ba trên ba trên một)
Phép lai hai gene của Mendel về hình dạng và màu hạt cho 556 hạt, mà ông phân thành bốn lớp [@mendel1866]. 9 : 3 : 3 : 1 tiên đoán gì cho mỗi lớp?

Tỉ lệ có 16 phần, nên với $N = 556$,
$$ 556 \times \tfrac{9}{16} = 312.75 \quad\text{round yellow}, $$
$$ 556 \times \tfrac{3}{16} = 104.25 \quad\text{round green}, $$
$$ 556 \times \tfrac{3}{16} = 104.25 \quad\text{wrinkled yellow}, $$
$$ 556 \times \tfrac{1}{16} = 34.75 \quad\text{wrinkled green}. $$
Bốn con số cộng lại thành $312.75 + 104.25 + 104.25 + 34.75 = 556$. Không con số nào là số nguyên, và không con số nào cần là số nguyên: mỗi con số là một trung bình mà một số đếm thực tiến đến, chứ không phải một tổng số hạt bạn phải thấy.
:::

Giờ bạn có, cho bất kì phép lai nào, hai tập số ở cùng một dạng: những con số bạn đếm được và những con số mà tỉ lệ dẫn bạn đến chỗ mong đợi. @fig:g1-03-chisq-worked, mà bạn gặp đầy đủ về sau, đặt hai tập cạnh nhau cho phép lai bốn lớp. Những khoảng chênh giữa chúng là nguyên liệu thô của phép kiểm định. Một khoảng chênh vài hạt trong một lớp một trăm thì chẳng là gì; một khoảng chênh bốn mươi thì là rất nhiều. Các mục tiếp theo làm cho "vài" và "rất nhiều" trở nên chính xác, trước hết bằng cách hỏi một số đếm đơn lẻ nên lệch đi bao xa vì cơ hội.

::: check chk:g1-03-why-fractions
Một phép lai được mong đợi cho đời con theo tỉ lệ 9 : 3 : 3 : 1. Mỗi lớp lấy phân số nào của đời con, và vì sao bốn phân số cộng lại thành một?
:::

::: check chk:g1-03-not-whole
Số lượng kì vọng của hạt nhăn xanh trong phép lai hai gene của Mendel là 34,75, không phải một số nguyên. Vì sao để nó ở 34,75 là đúng, và bạn mất gì nếu làm tròn nó thành 35?
:::

::: check chk:g1-03-expected-240
Một phép lai ba trên một cho tất cả 240 đời con. Hãy tính số lượng kì vọng của mỗi loại. Rồi nói vì sao một số đếm thực 185 và 55 không phải là dấu hiệu rằng tỉ lệ sai.
:::
