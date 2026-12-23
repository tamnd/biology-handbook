---
title: Khi nào một số đếm hợp với một tỉ lệ?
source: content/G1-genetics/03-chance-and-evidence/04-when-does-a-count-fit.md
source_hash: 3d67efac
translator: agent:g1-c1-03
reviewed_by: ""
---

Hãy trở lại với người trồng trong các tiên đoán mở đầu. Một phép lai ba trên một cho 100 đời con, và người trồng đếm được 85 thuộc một loại và 15 thuộc loại kia, nơi tỉ lệ tiên đoán 75 và 25. Khoảng chênh đó là sự rung lắc thông thường của một số đếm, hay nó quá lớn, nên tỉ lệ ba trên một sai? @sec:counting-a-family đã cho thấy một số đếm lệch khỏi số lượng kì vọng của nó vì cơ hội, và lệch bao xa một cách gần đúng. Phép kiểm định trong mục này biến ý tưởng đó thành một con số duy nhất và một phán quyết. Đó là phép kiểm định chi bình phương, mà bạn đã gặp ở trường (Tập S25) và mà chương này đưa vào làm việc trên các phép lai.

Trước mọi con số, hãy phát biểu rõ ràng khẳng định mà bạn đang kiểm định. Trong phép kiểm định này khẳng định luôn có cùng một hình dạng: rằng đời con theo tỉ lệ, và mọi khoảng chênh giữa số đếm và các số lượng kì vọng là công của cơ hội. Khẳng định này có một cái tên, mượn từ thống kê.

::: definition def:null-hypothesis (Giả thuyết không)
**Giả thuyết không** là khẳng định mà phép kiểm định đưa ra xét xử: rằng đời con theo tỉ lệ đã nêu, và rằng những khác biệt giữa các số lượng đếm được và kì vọng là do cơ hội. Phép kiểm định không cố gắng chứng minh khẳng định này. Nó chỉ hỏi liệu số đếm có cho đủ lí do để bác bỏ nó hay không.
:::

Giả thuyết không là một lựa chọn chữ nghĩa cẩn thận. Nó không nói tỉ lệ là đúng; nó nói dữ liệu không cho lí do nào để nghi ngờ nó. Một phép kiểm định có thể bác bỏ giả thuyết không, khi số đếm lệch quá xa so với cơ hội, hoặc nó có thể không bác bỏ được, khi số đếm ở đủ gần. Nó không bao giờ có thể chứng minh giả thuyết không là đúng, vì nhiều tỉ lệ có thể hợp với cùng một số đếm. Lối lập luận một chiều này chạy xuyên suốt toàn bộ việc kiểm định thống kê, và @sec:chance-and-evidence-wrong-ideas trở lại với những sai lầm mà nó mời gọi.

Giờ hãy dựng con số. Với mỗi lớp bạn có một số lượng đếm được, số đếm quan sát $O$, và một số lượng kì vọng $E$ từ @sec:expected-numbers. Hiệu của chúng $O - E$ là khoảng chênh cho lớp đó. Bạn muốn cộng các khoảng chênh trên tất cả các lớp thành một thước đo duy nhất về việc cả số đếm xa tỉ lệ bao nhiêu. Ba bước đơn giản làm nên một thước đo tốt. Bình phương mỗi khoảng chênh, để một khoảng chênh trên và một khoảng chênh dưới số lượng kì vọng đều tính là một sai lệch và không triệt tiêu nhau. Chia mỗi khoảng chênh đã bình phương cho số lượng kì vọng của lớp nó, để một khoảng chênh năm hạt tính nhiều hơn trong một lớp mười so với trong một lớp một nghìn. Rồi cộng trên các lớp. Kết quả là con số chi bình phương.

::: definition def:goodness-of-fit (Con số chi bình phương về độ khớp)
Con số chi bình phương đo **mức độ phù hợp** giữa một số đếm và một tỉ lệ. Với các số đếm quan sát $O$ và các số lượng kì vọng $E$ trên các lớp,
$$ \chi^{2} = \sum \frac{(O - E)^{2}}{E}, $$
tổng chạy qua mọi lớp. Một chi bình phương gần không nghĩa là số đếm nằm gần tỉ lệ; một chi bình phương lớn nghĩa là nó nằm xa tỉ lệ. Thước đo cân mỗi khoảng chênh với kích thước của lớp nó, qua phép chia cho $E$.
:::

Hãy đọc công thức thật chậm, vì mỗi phần đều xứng đáng với chỗ của nó. Việc bình phương loại bỏ dấu, để các khoảng chênh ngược chiều cộng vào nhau thay vì triệt tiêu. Phép chia cho $E$ là một sự tỉ lệ hoá công bằng. Nó hỏi không phải khoảng chênh là bao nhiêu hạt, mà khoảng chênh lớn bao nhiêu bên cạnh con số được kì vọng ở đó. Vậy một lớp ít đời con và một lớp nhiều đời con được cân trên cùng một mức. Và tổng gom mọi lớp vào một con số, nên một số đếm lệch chút ít ở nhiều lớp và một số đếm lệch nhiều ở một lớp đều có thể được phán xét.

::: example ex:g1-03-chisq-monohybrid (Con số chi bình phương cho hạt trơn và nhăn của Mendel)
Mendel đếm được 5,474 hạt trơn và 1,850 hạt nhăn, và tỉ lệ ba trên một tiên đoán 5,493 và 1,831 (@sec:expected-numbers) [@mendel1866]. Số đếm cách tỉ lệ bao xa?

Các khoảng chênh là $5{,}474 - 5{,}493 = -19$ cho trơn và $1{,}850 - 1{,}831 = 19$ cho nhăn. Bình phương mỗi cái, chia cho số lượng kì vọng của lớp nó, và cộng:
$$ \frac{(-19)^{2}}{5{,}493} + \frac{(19)^{2}}{1{,}831} = \frac{361}{5{,}493} + \frac{361}{1{,}831} = 0.066 + 0.197 = 0.26. $$
Con số chi bình phương là 0,26, nhỏ. Số đếm nằm gần ba trên một. Việc 0,26 có đủ nhỏ để tỉ lệ đứng vững hay không là công việc của @sec:degrees-of-freedom-and-a-critical-value, nơi cho con số để so sánh với nó.
:::

Hãy trở lại với 85 và 15 của người trồng. Các số lượng kì vọng là 75 và 25, nên các khoảng chênh là $+10$ và $-10$, và con số chi bình phương là $(10)^2/75 + (10)^2/25 = 1.33 + 4.0 = 5.33$. Hãy giữ con số đó. Nó lớn hơn 0,26 của Mendel nhiều, điều đã gợi ý rằng số đếm này hợp với ba trên một kém hơn hẳn. Nhưng một con số chi bình phương tự nó chẳng có nghĩa gì. Một số đếm lớn sẽ chất chồng một chi bình phương lớn từ nhiều khoảng chênh nhỏ trung thực, và một số đếm nhỏ cho một chi bình phương nhỏ, nên bạn không thể đọc con số thô là tốt hay xấu. Bạn cần so sánh nó với cái mà cơ hội sẽ cho, và để làm vậy bạn cần thêm hai thứ: bậc tự do, và một giá trị tới hạn. Chúng là mục tiếp theo.

::: check chk:g1-03-null-words
Hãy phát biểu giả thuyết không cho một phép kiểm định một phép lai ba trên một trong một câu. Vì sao phép kiểm định không bao giờ đặt ra để chứng minh khẳng định này là đúng?
:::

::: check chk:g1-03-why-square
Trong công thức chi bình phương, vì sao mỗi khoảng chênh $O - E$ được bình phương trước khi được cộng, và vì sao mỗi khoảng chênh đã bình phương được chia cho $E$?
:::

::: check chk:g1-03-grower-number
Với số đếm 85 và 15 của người trồng so với một kì vọng 75 và 25, hãy tự mình tính con số chi bình phương và kiểm tra rằng bạn được 5,33. Nó lớn hơn hay nhỏ hơn 0,26 của Mendel, và điều đó gợi ý gì?
:::
