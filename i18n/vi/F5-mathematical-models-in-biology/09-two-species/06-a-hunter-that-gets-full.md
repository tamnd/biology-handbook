---
title: Một kẻ săn biết no
source: content/F5-mathematical-models-in-biology/09-two-species/06-a-hunter-that-gets-full.md
source_hash: "7585cef5"
translator: agent:f5-ch09
reviewed_by: ""
---

Hãy bịt mắt một người bạn. Ghim những miếng giấy nhám tròn lên bàn và để bạn ấy gõ quanh bằng một ngón tay. Mỗi miếng tìm được thì nhặt lên để sang bên, rồi gõ tiếp. Crawford Holling kể lại trò chơi này năm 1959: mỗi lần gõ một phút, với 4 miếng trên bàn và nhiều nhất là 256 [@holling1959].

Khi có ít miếng, số miếng gấp đôi thì số tìm được cũng gấp đôi. Khi có nhiều, điều đó không còn đúng. Bàn tay bận để các miếng sang bên. Số tìm được tăng ngày càng chậm [@ginoux2018].

Linh miêu cũng ở vào tình thế ấy. Đuổi, giết, ăn và nghỉ đều tốn thời gian, và trong lúc đó nó không bắt được con thỏ nào khác. Mô hình của ta không có điều này. Trong đó, một con linh miêu giữa một triệu con thỏ ăn nhiều gấp một trăm lần khi ở giữa mười nghìn con.

## Thời gian cho một bữa ăn

::: derivation der:f5-09-full (Kẻ săn mồi ăn được bao nhiêu khi bữa ăn tốn thời gian)
Hãy theo một đơn vị kẻ săn mồi trong một năm. Một phần $S$ của năm dành cho việc tìm, và phần còn lại cho các bữa ăn. Trong lúc tìm, kẻ săn mồi gặp con mồi với tốc độ $bx$ như trước. Vậy trong một năm nó bắt được $b x S$ con mồi. Giả sử mỗi con tốn thời gian $h$. Hai phần lấp đầy cả năm:
$$ S + h \cdot b x S = 1, \qquad \text{nên} \qquad S = \frac{1}{1 + b h x}. $$
Vì thế số bắt được trong một năm là
$$ b x S = \frac{b x}{1 + b h x}. $$ {#eq:f5-09-catch}
:::

Hãy kiểm tra hai đầu. Khi con mồi ít, $bhx$ nhỏ so với 1, và số bắt được là $bx$: mô hình cũ. Khi con mồi nhiều, số 1 không còn ảnh hưởng, và số bắt được gần $1/h$. Một kẻ săn mồi không thể ăn nhiều hơn số bữa vừa trong một năm của nó. Đường cong có cùng dạng mà Chương 6, Liên kết và enzyme, tìm ra cho một enzyme đang bận với cơ chất của nó.

::: example ex:f5-09-meals (Một con linh miêu no ăn bao nhiêu)
Lấy một phần tư năm cho $h$ theo đơn vị của ta, và 0,04 cho $b$ như trước, nên $b h = 0.01$. Ở $x = 100$ thỏ, số bắt được theo mô hình cũ là $0.04 \times 100 = 4$, theo đơn vị của ta nghĩa là 400 con thỏ mỗi năm cho một con linh miêu. Số bắt được mới là $4/(1 + 0.01 \times 100) = 2$, tức 200 con thỏ. Dù có bao nhiêu thỏ, số bắt được vẫn ở dưới $1/0.25 = 4$, tức 400 con. Phần (a) của @fig:f5-09-full-hunter vẽ cả hai. (Các con số là bịa ra.)
:::

::: figure fig:f5-09-full-hunter {fig=f5-09-full-hunter width=1 alt="Phần a: số thỏ một con linh miêu ăn trong một năm theo số thỏ; một đường thẳng đứt nét, và một đường cong liền uốn về phía một mức chấm chấm ở 400. Phần b: một lượt chạy xoắn vào một điểm đặc ở 100 thỏ và 20 linh miêu. Phần c: một lượt chạy từ bên trong và một lượt từ bên ngoài đều kết thúc trên một vòng dày quanh một điểm rỗng."}
(a) Số thỏ một con linh miêu ăn trong một năm, khi không tính thời gian bữa ăn (đứt nét) và khi có tính (nét liền). (b) Kẻ săn mồi biết no, và chỗ cho 200 con thỏ: lượt chạy đi tới đứng yên. (c) Chỗ cho 400 con thỏ: các lượt chạy từ trong và từ ngoài đi tới cùng một vòng. Các con số là bịa ra.
:::

## Con mồi cũng có giới hạn

Chỗ trống thứ hai là con mồi tăng không dừng. Chương 4, Giới hạn của tăng trưởng, có cách chữa: mức tăng trên mỗi cá thể giảm khi con số tới gần một mức $K$, đó là [[logistic-equation|phương trình logistic]]. Hãy đưa điều này vào mô hình đầu tiên và tạm bỏ thời gian bữa ăn ra:

$$ \frac{dx}{dt} = a x \left( 1 - \frac{x}{K} \right) - b x y, \qquad \frac{dy}{dt} = d x y - c y. $$ {#eq:f5-09-limit}

Con mồi vẫn đứng yên ở $x^* = c/d$, còn kẻ săn mồi bây giờ ở $y^* = (a/b)(1 - x^*/K)$. Đại lượng bảo toàn trở thành thế nào? Hãy lấy lại $V$, với $b y^*$ ở chỗ của $a$. Cùng phép biến đổi như trong @prop:f5-09-conserved để lại một số hạng:

$$ \frac{dV}{dt} = -\frac{a d}{K} (x - x^*)^2. $$ {#eq:f5-09-downhill}

Số này không bao giờ lớn hơn không. Vậy lượt chạy mất độ cao trong bát ở mọi lúc mà $x$ không ở $x^*$. Nó xoắn vào trong và đi tới đứng yên. Dù $K$ lớn đến đâu, miễn là nó lớn hơn $x^*$ và không vô hạn, các vòng bất tận đều biến mất. Sự đông đúc nhỏ nhất trong đám con mồi phá huỷ chính điều làm mô hình nổi tiếng.

## Cả hai cùng nhau

Bây giờ hãy cho kẻ săn mồi cả thời gian bữa ăn. Hai thay đổi kéo về hai phía ngược nhau. Sự đông đúc làm dao động dịu lại. Kẻ săn mồi biết no thì khuấy nó lên: khi con mồi nhiều, mỗi kẻ săn mồi lấy một phần nhỏ hơn của chúng, nên con mồi vượt khỏi kẻ săn mồi trong một thời gian.

$$ \frac{dx}{dt} = a x \left( 1 - \frac{x}{K} \right) - \frac{b x y}{1 + b h x}, \qquad \frac{dy}{dt} = \frac{d \cdot x y}{1 + b h x} - c y. $$ {#eq:f5-09-both}

Phía nào thắng thì tuỳ vào $K$. Michael Rosenzweig và Robert MacArthur tìm ra một quy tắc từ hình dạng của các nullcline [@rosenzweig1963]. Với các con số của ta, ranh giới nằm ở $K = 300$. Đây là điều các lượt chạy của chính chúng tôi cho; phần (b) và (c) của @fig:f5-09-full-hunter cho thấy hai lượt cuối.

| Mô hình | Lượt chạy làm gì | Nó có nhớ chỗ bắt đầu không? |
| --- | --- | --- |
| cặp đơn giản nhất | đi quanh vòng riêng của nó mãi mãi | có |
| con mồi có giới hạn, $K = 200$ | xoắn vào, với các đỉnh của thỏ 69, 55 và 52 quanh chỗ đứng yên ở 50 | không |
| giới hạn và kẻ săn biết no, $K = 200$ | xoắn vào 100 thỏ và 20 linh miêu | không |
| giới hạn và kẻ săn biết no, $K = 400$ | đi tới một vòng, thỏ từ 14,5 đến 315 | không |

Dòng cuối là điều mà loài thỏ đòi hỏi: một [[limit-cycle|chu trình giới hạn]], một vòng có kích cỡ của riêng nó. Sau một mùa đông khắc nghiệt, lượt chạy tìm được đường về vòng đó.

Nâng $K$ là cho con mồi ăn tốt hơn. Trong mô hình này, điều đó biến một cặp yên tĩnh thành một cặp dữ dội, trong đó con mồi giảm còn 14,5. Rosenzweig gọi đó là nghịch lí của sự làm giàu [@rosenzweig1971]. Đây là một kết quả về các mô hình. Một cái hồ hay một khu rừng có làm như vậy không thì phải đi tìm, từng nơi một.

## Trong thuỷ tinh

::: evidence ev:f5-09-flasks (Kẻ săn và con mồi có dao động khi ở đó không có gì khác không?)
*Câu hỏi.* Một kẻ săn mồi và một con mồi có thể dao động trong một cái bình mà không có thay đổi nào từ bên ngoài không?

*Phương pháp.* Georgii Gause nuôi *Paramecium aurelia*, một tế bào đơn độc biết bơi và biết ăn, với một loại nấm men làm thức ăn. Mỗi ngày Gause dùng tay điều chỉnh mức tăng của nấm men và mức mất của *Paramecium* về $1.0$ và $0.45$ mỗi ngày. Vậy $a$ và $c$ đã biết trước lượt chạy [@gause1935].

*Quan sát.* Kẻ săn mồi và con mồi được đếm trong suốt thời gian đó. Bài báo không có bình thứ hai không chứa kẻ săn mồi, nên phép thử là sự so sánh với các phương trình.

*Kết quả.* Kẻ săn mồi đạt đỉnh vào khoảng ngày 1, ngày 8 và ngày 17, lần nào cũng sau nấm men. Thế là 8 ngày cho một vòng, đọc từ hình. Công thức $2\pi/\sqrt{ac}$ cho 9,4 ngày, không khớp chỉnh gì cả.

*Loại trừ.* Ý cho rằng dao động luôn cần thời tiết, bệnh tật hoặc một loài thứ ba.

*Còn bỏ ngỏ.* Ba đỉnh không thể phân biệt một vòng trung tính với một vòng có kích cỡ riêng, hoặc với một đường xoắn chậm.
:::

Một cặp khác của Gause đi theo lối khác. *Didinium nasutum* nuốt trọn *Paramecium caudatum*. Trong một chất lỏng trong suốt, nó ăn hết tất cả rồi chết đói. Dao động chỉ xuất hiện khi Gause thả thêm những con vật mới vào, hết lần này đến lần khác [@gause1934]. Một phương trình trơn tru có thể xuống tới một phần nghìn con vật rồi lại đi lên. Một quần thể thật thì không thể. Chương 12, Những con số nhỏ, tiếp tục chuyện này.

Từ đó tới nay thuỷ tinh đã làm tốt hơn. Trong một nghiên cứu năm 2020, những kẻ săn mồi trong sinh vật phù du và loài tảo của chúng đã dao động tới khoảng 50 vòng. Đôi khi chúng lạc nhịp, dù bên ngoài không có gì thay đổi, rồi lại tìm được nhịp cũ [@blasius2020]. Đó là cách một chu trình giới hạn cư xử khi có chút nhiễu, còn một vòng trung tính thì không.

::: check chk:f5-09-meal-time
Với $b = 0.04$ và $h = 0.25$, ở bao nhiêu con thỏ thì một con linh miêu bắt được một nửa mức trần của nó?
:::

::: check chk:f5-09-three-pushes
Bạn giết một nửa số con mồi trong ba bể. Một bể trở về một con số cố định. Một bể trở về dao động cũ của nó. Một bể tiếp tục với một dao động cỡ khác. Mô hình nào của mục này hợp với mỗi bể?
:::
