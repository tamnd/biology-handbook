---
title: Liên kết và enzyme
source: content/F5-mathematical-models-in-biology/06-binding-and-enzymes/index.md
source_hash: "5045944f"
translator: agent:f5-ch06
reviewed_by: ""
---

::: figure fig:f5-06-opening-plate {fig=f5-06-opening-plate width=1 alt="Hình vẽ hai tế bào nấm men. Tế bào bên phải toả ra những chấm nhỏ, dày ở gần nó và thưa dần về bên trái. Tế bào bên trái có những chén nhỏ trên bề mặt; phần lớn các chén ở phía bạn tình đang giữ một chấm. Nó đã bắt đầu mọc một chỗ phồng về phía bạn tình."}
Hai tế bào nấm men thuộc hai kiểu đối nhau (hình vẽ, không theo tỉ lệ). Tế bào bên trái bắt mùi của tế bào bên phải bằng những cái chén trên bề mặt, và nó đã bắt đầu mọc về phía bạn tình.
:::

Tế bào nấm men không biết bơi. Nó nằm trên một quả nho và ở yên chỗ nó rơi xuống. Vậy mà nó vẫn tìm được bạn tình. Nấm men có hai kiểu, gọi là *a* và *alpha*. Các tế bào alpha toả ra một mùi, đó là một chuỗi 13 amino acid có tên *alpha-factor*. Tế bào kiểu *a* bắt được mùi ấy thì ngừng phân chia và mọc một chỗ phồng về phía nguồn mùi. Ở đó hai tế bào gặp nhau và hợp làm một [@alberts2023].

Để làm việc này, tế bào chỉ có khoảng 13 000 cái chén nhỏ trên bề mặt. Đó là các thụ thể, mỗi cái có chỗ cho một phân tử mùi [@raths1988]. Một phân tử rơi vào chén, ở lại vài phút rồi lại rơi ra. Mùi mạnh tới đâu, tế bào chỉ biết được qua số chén đang đầy.

Bây giờ hãy tăng mùi lên gấp đôi. Số chén đầy có tăng gấp đôi không? Khi mùi loãng thì gần như có. Khi mùi đặc thì hầu như chẳng có gì đổi, vì phần lớn các chén đã đầy rồi. Giữa hai trường hợp ấy là một đường cong đi lên, uốn xuống rồi nằm ngang. Bạn gặp lại đúng chỗ uốn ấy trong công việc của một enzyme và trong bữa ăn của một con thú săn mồi. *Những phân tử gặp nhau rồi chia tay tạo ra một đường cong biết uốn như thế nào?*

## Mục tiêu

Sau chương này bạn có thể:

- viết phương trình của sự thay đổi cho những phân tử gặp nhau rồi chia tay, và tìm mức cân bằng của nó;
- nói liên kết đi tới cân bằng nhanh chừng nào, và vì sao có nhiều ligand hơn thì nó tới sớm hơn;
- tìm đồng hồ nhanh và đồng hồ chậm trong một mô hình, và đặt phần nhanh vào trạng thái tựa ổn định;
- suy ra đường cong Michaelis-Menten, và dùng một con số để thử xem có được phép dùng nó không;
- đo một đường cong như vậy bằng nấm men và peroxide loãng;
- dùng hàm Hill cho một đường cong dốc hơn, và nói số mũ của nó không cho biết điều gì.

## Bạn đã sẵn sàng chưa?

Nếu có câu nào chưa trả lời được, hãy đọc lại chỗ ghi sau câu hỏi. Các câu trả lời ở đầu phần lời giải.

::: check chk:f5-06-ready
1. Mỗi giờ một cái hộp nhận 60 con chim, và mỗi con rời đi với tốc độ một phần hai mỗi giờ. Khi không còn gì thay đổi nữa thì trong hộp có bao nhiêu con? (Chương 3, Tốc độ thay đổi.)
2. Thời gian bán huỷ của một thứ đang phân rã phụ thuộc vào cái gì? (Tập F2, Chương 12.)
3. Tốc độ của một bước giữa hai loại phân tử phụ thuộc vào hai nồng độ như thế nào? (Tập F2, Chương 12.)
4. \qty{1}{µmol/L} nghĩa là gì, và bằng bao nhiêu nmol/L? (Tập F1.)
5. Giải $\dfrac{y}{1 - y} = 3$ để tìm $y$. (Toán phổ thông.)
:::

## Bản đồ của chương

@fig:f5-06-chapter-map vẽ con đường đi. Bạn bắt đầu với một cái chén và một phân tử. Sau đó một enzyme thêm vào một bước chậm, và một mẹo với hai đồng hồ biến ba phương trình thành một. Bạn sẽ thấy mẹo ấy thất bại trong một chiếc lá xanh. Sau một bài thực hành trong bếp, bạn gặp những đường cong dốc hơn nhiều so với đường cong mà một cái chén có thể tạo ra.

::: figure fig:f5-06-chapter-map {fig=f5-06-chapter-map width=0.95 alt="Một con đường với sáu chặng có đánh số, mỗi chặng có một hình nhỏ: một cái chén với một chấm, một đường cong đi lên tới một mức, một đồng hồ nhỏ và một đồng hồ lớn, một chiếc lá, một cái ly với một đĩa giấy, và một bậc dốc."}
Sáu chặng: liên kết, lối tắt cho enzyme và giới hạn của nó, một bài thực hành, và những đường cong dốc.
:::

## Hãy dự đoán

Hãy viết câu trả lời ra giấy trước khi đọc tiếp.

1. Các tế bào nằm trong nước có mùi, và sau một thời gian thì một nửa số chén của chúng đầy. Bạn làm lại y như vậy với mùi mạnh gấp mười lần. Các chén đi tới mức mới sớm hơn, muộn hơn hay sau cùng một thời gian?
2. Một vi khuẩn chuyển hướng động cơ của nó bằng một phân tử tín hiệu. Với một cái chén đơn giản, tín hiệu phải tăng 81 lần thì chén mới đi từ đầy 10 phần trăm tới đầy 90 phần trăm. Với động cơ, tín hiệu phải tăng bao nhiêu: 80 lần, 10 lần, 3 lần, hay thêm một nửa?

@sec:how-fast-binding-settles trả lời câu thứ nhất, và @sec:the-hill-curve trả lời câu thứ hai.
