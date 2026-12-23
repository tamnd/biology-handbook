---
title: Hai quy tắc của cơ hội
source: content/G1-genetics/03-chance-and-evidence/01-two-rules-of-chance.md
source_hash: 9b4b61de
translator: agent:g1-c1-03
reviewed_by: ""
---

Hãy lấy một cây đậu lai tự thụ phấn. Chương 2 đã cho thấy điều gì đang diễn ra bên trong nó. Cây mang hai nhân tố cho hình dạng hạt, một trơn và một nhăn. Khi nó làm ra một tế bào sinh dục, tế bào ấy nhận một trong hai nhân tố, chọn ngẫu nhiên, như một đồng xu được tung nhận một trong hai mặt. Một hạt hình thành khi một tế bào phấn gặp một tế bào trứng, nên mỗi hạt rút một nhân tố từ phía phấn và một từ phía trứng. Hai lần rút, mỗi lần là một cơ hội công bằng một-trong-hai, quyết định cái hạt. Các số đếm trong cả một quả đến từ việc cộng gộp nhiều cặp rút như vậy. Để tiên đoán chúng bạn cần kết hợp các cơ hội của những lần rút đơn lẻ, và có hai cách để làm điều đó.

Bản thân ý niệm về một xác suất đến từ Toán 3.0, Tập S21, và chương này coi nó là đã biết. Một xác suất là một con số từ 0 đến 1 nói một kết cục xảy ra bao nhiêu lần trong dài hạn: 0 không bao giờ, 1 luôn luôn, và 1/2 cho một đồng xu công bằng. Mọi thứ ở đây được xây dựng từ một ý niệm đó cùng hai quy tắc.

Quy tắc thứ nhất dành cho một kết cục cần vài điều xảy ra cùng nhau. Một hạt chỉ nhăn nếu nó rút nhân tố nhăn từ phấn *và* nhân tố nhăn từ trứng. Mỗi lần rút có cơ hội 1/2, và hai lần rút độc lập với nhau: nhân tố mà phấn mang chẳng cho bạn biết gì về nhân tố mà trứng mang. Với các biến cố độc lập, bạn nhân.

::: definition def:product-rule (Quy tắc nhân)
**Quy tắc nhân** nói rằng cơ hội để hai hay nhiều biến cố độc lập cùng xảy ra là tích các cơ hội riêng của chúng. Nếu biến cố $A$ có cơ hội $P(A)$ và biến cố $B$ có cơ hội $P(B)$, và hai biến cố không ảnh hưởng lẫn nhau, thì
$$ P(A \text{ and } B) = P(A) \times P(B). $$
Hai biến cố là độc lập khi biết rằng một biến cố đã xảy ra không làm thay đổi cơ hội của biến cố kia.
:::

Vậy một hạt nhăn từ một cây lai tự thụ có cơ hội $1/2 \times 1/2 = 1/4$. Chính phép nhân đó cho ra các hạt khác. Một hạt thuần trơn (hai nhân tố trơn) có cơ hội $1/2 \times 1/2 = 1/4$. Nó lại là một cây lai (mỗi loại một nhân tố) theo hai cách, trơn-từ-phấn với nhăn-từ-trứng hoặc ngược lại, và lát nữa bạn sẽ thấy cách cộng chúng.

Quy tắc nhân vươn qua các gene cũng như trong nội bộ một gene. Hình dạng hạt và màu hạt được mang bởi những nhân tố phân li độc lập, đó là nơi tỉ lệ 9 : 3 : 3 : 1 của một phép lai hai gene đến từ (Th27, được chứng minh trong Chương 2). Một hạt vừa nhăn vừa xanh cần một kết quả nhăn, cơ hội $1/4$, *và* một kết quả xanh, cơ hội $1/4$. Những cái này độc lập, nên cơ hội của cả hai là $1/4 \times 1/4 = 1/16$, phần nhỏ nhất của khuôn mẫu 9 : 3 : 3 : 1.

::: example ex:g1-03-all-dominant (Cả ba đều trội từ một cây lai ba gene)
Một cây là lai cho ba gene độc lập cùng lúc, và được tự thụ phấn. Cơ hội để một trong các đời con của nó biểu hiện dạng trội của cả ba tính trạng là bao nhiêu?

Với một cây lai tự thụ đơn lẻ, dạng trội xuất hiện với cơ hội $3/4$ (bạn sẽ cộng hai phần của con số này ở dưới). Ba gene phân li độc lập, nên theo quy tắc nhân cơ hội của dạng trội ở cả ba là
$$ \frac{3}{4} \times \frac{3}{4} \times \frac{3}{4} = \frac{27}{64} = 0.42. $$
Vậy khoảng 27 trong mỗi 64 đời con, hơi dưới một nửa, biểu hiện cả ba dạng trội. Con số 27 là phần lớn nhất của khuôn mẫu 27 : 9 : 9 : 9 : 3 : 3 : 3 : 1 của một phép lai ba gene.
:::

Quy tắc thứ hai dành cho một kết cục có thể xảy ra theo nhiều hơn một cách riêng rẽ. Một hạt biểu hiện dạng trơn nếu nó thuần trơn *hoặc* là một cây lai, vì cả hai đều trông trơn. Hai điều này không thể cùng đúng với một hạt, nên chúng loại trừ lẫn nhau, và với các biến cố loại trừ lẫn nhau, bạn cộng.

::: definition def:sum-rule (Quy tắc cộng)
**Quy tắc cộng** nói rằng cơ hội của một trong hai biến cố loại trừ lẫn nhau là tổng các cơ hội riêng của chúng. Nếu các biến cố $A$ và $B$ không thể cùng xảy ra một lúc, thì
$$ P(A \text{ or } B) = P(A) + P(B). $$
Hai biến cố loại trừ lẫn nhau khi sự xảy ra của một biến cố không để chỗ nào cho biến cố kia.
:::

Vậy dạng trơn của một cây lai tự thụ có cơ hội $1/4 + 1/2 = 3/4$: $1/4$ cho một hạt thuần trơn cộng $1/2$ cho một cây lai, cũng trông trơn. Dạng nhăn có cơ hội $1/4$. Trơn trên nhăn là $3/4$ trên $1/4$, tức là ba trên một. Hai quy tắc cùng nhau đã dựng lại tỉ lệ của số đếm mở đầu từ những lần rút đơn lẻ làm nên nó.

::: example ex:g1-03-two-ways (Một hạt thuần chủng cho cả hai)
Từ một cây lai hai gene tự thụ, cơ hội để một hạt thuần chủng cho cả hai tính trạng, tức là mang hai nhân tố giống hệt nhau ở mỗi gene, là bao nhiêu?

Ở một gene, một hạt mang hai nhân tố giống hệt nhau theo hai cách loại trừ lẫn nhau: hai nhân tố trơn, cơ hội $1/4$, hoặc hai nhân tố nhăn, cơ hội $1/4$. Theo quy tắc cộng cơ hội thuần chủng ở gene đó là $1/4 + 1/4 = 1/2$. Hai gene độc lập, nên theo quy tắc nhân cơ hội thuần chủng ở cả hai là
$$ \frac{1}{2} \times \frac{1}{2} = \frac{1}{4}. $$
Ví dụ đã làm này dùng cả hai quy tắc lần lượt: cộng qua các cách một gene có thể thuần chủng, rồi nhân qua hai gene độc lập. Hầu hết các bài toán trong chương này được dựng theo cùng cách.
:::

Thứ tự luôn như nhau. Chia kết cục thành những lần rút đơn lẻ. Nhân dọc theo một đường mà vài điều phải cùng xảy ra. Cộng qua những đường riêng rẽ đến cùng một kết quả. @fig:g1-03-product-sum vẽ điều này cho cây lai tự thụ, với hai lần rẽ nhánh cho hai lần rút. Bạn tìm cơ hội của một đường bằng cách nhân dọc theo nó, và cơ hội của một loại hạt bằng cách cộng các đường kết thúc ở nó.

::: figure fig:g1-03-product-sum {fig=g1-03-product-sum width=0.95 alt="Một cây xác suất cho một cây lai tự thụ phấn. Bên trái một điểm đơn tách thành hai nhánh cho lần rút phấn, mỗi nhánh dán nhãn một phần hai: nhân tố trơn R và nhân tố nhăn r. Mỗi nhánh đó lại tách thành hai nhánh cho lần rút trứng, mỗi nhánh dán nhãn một phần hai, cho bốn điểm kết thúc: R với R, R với r, r với R, r với r. Bên cạnh mỗi điểm kết thúc là tích của hai số một phần hai, tức một phần tư. Một dấu ngoặc bên phải gộp bốn điểm kết thúc thành các loại hạt: điểm RR đơn là thuần trơn, cơ hội một phần tư; hai điểm pha trộn Rr và rR được cộng để cho cây lai, cơ hội một phần hai; điểm rr đơn là nhăn, cơ hội một phần tư. Một ghi chú ghi nhân dọc theo một nhánh, cộng qua các nhánh cho cùng một hạt."}
Nhân dọc theo một nhánh; cộng qua các nhánh kết thúc ở cùng một hạt. Hai đường pha trộn đều cho một hạt lai trông trơn, nên các cơ hội của chúng cộng lại thành $1/2$. Thuần trơn và cây lai đều trông trơn, nên dạng trơn có cơ hội $1/4 + 1/2 = 3/4$.
:::

::: check chk:g1-03-multiply-or-add
Một hạt từ một cây lai tự thụ chỉ nhăn nếu nó rút nhân tố nhăn từ cả hai cây bố mẹ. Bạn nhân hay cộng hai cơ hội một phần hai, và vì sao? Kết quả là bao nhiêu?
:::

::: check chk:g1-03-round-three-quarters
Hãy chỉ ra, dùng cả hai quy tắc, vì sao dạng trơn của một cây lai tự thụ có cơ hội $3/4$. Nêu bước nào dùng quy tắc nhân và bước nào dùng quy tắc cộng.
:::

::: check chk:g1-03-independent
Quy tắc nhân cần hai lần rút độc lập. Bằng lời của bạn, độc lập nghĩa là gì ở đây, và vì sao lần rút từ phấn độc lập với lần rút từ trứng?
:::
