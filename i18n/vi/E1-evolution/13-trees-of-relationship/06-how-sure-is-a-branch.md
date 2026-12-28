---
title: Một nhánh chắc đến đâu?
source: content/E1-evolution/13-trees-of-relationship/06-how-sure-is-a-branch.md
source_hash: a144b68b
translator: agent:e1-ch13
reviewed_by: ""
---

Tám phiếu so với bốn. Thế đã đủ chưa? Nếu bạn đọc gene sữa của một con cá voi khác, hay một đoạn cách đó một ít, bạn sẽ được chín so với ba, hay năm so với sáu? Bạn không thể quay lại và cho tiến hoá chạy lần nữa. Nhưng bạn có thể hỏi những chữ cái đang có xem chúng nhất trí với nhau đến mức nào.

## Rút lại các cột

Năm 1985, Joseph Felsenstein đề xuất một cách làm [@felsenstein1985bootstrap]. Lấy 431 cột của gene sữa và viết mỗi cột lên một hạt. Bỏ các hạt vào túi. Rút một hạt, ghi lại cột của nó, *rồi trả nó lại*. Làm như thế 431 lần. Bây giờ bạn có một gene mới dài bằng gene cũ, làm từ các cột cũ. Có cột nằm trong đó hai hoặc ba lần, và có cột vắng mặt. Hãy đếm phiếu và ghi lại cặp thắng. Rồi làm lại tất cả từ đầu, một nghìn lần.

Nếu các cột nhất trí, hà mã và cá voi thắng trong gần như cả nghìn mẫu. Nếu khoảng dẫn phụ thuộc vào hai hay ba cột, thì các cột ấy vắng mặt trong nhiều mẫu, và những cặp khác thường xuyên thắng. @fig:e1-13-repeat-samples cho thấy phương pháp và kết quả.

::: figure fig:e1-13-repeat-samples {fig=e1-13-repeat-samples width=1 alt="Bên trái là một dải hình về phương pháp: một hàng các cột chữ cái, rồi một hàng mới trong đó có cột đứng hai lần và có cột vắng mặt, rồi phép đếm phiếu. Bên phải là các thanh cho bốn phép thử của cặp hà mã và cá voi trong 1000 mẫu lặp lại. So với lợn: kappa-casein 88 phần trăm, BRCA1 hơn 99 phần trăm. So với bò: kappa-casein 56 phần trăm, BRCA1 61 phần trăm. Một đường nét đứt nằm ở 95 phần trăm."}
Các mẫu lặp lại. Trái: một bộ cột mới được rút từ bộ cũ, có cột hai lần và có cột vắng mặt. Phải: phần của 1000 mẫu mà ở đó hà mã và cá voi có nhiều phiếu nhất. Các số đếm lấy từ dữ liệu của @lab:e1-13-hippo-votes.
:::

Máy tính của chúng tôi đã làm việc này cho gene sữa. Hà mã và cá voi thắng trong 88 trên 100 mẫu, còn lợn và hà mã thắng trong 12 mẫu kia. Với các chữ của *BRCA1*, hà mã và cá voi thắng trong hơn 99 trên 100 mẫu. Phần này gọi là *độ ủng hộ* của nhánh, và các cây trong bài báo khoa học ghi nó thành một con số nhỏ ở nút. Quyển E3 bàn đầy đủ về [[branch-support>|độ ủng hộ của nhánh]]. Felsenstein đề xuất gọi một nhóm là được ủng hộ tốt khi nó trở lại trong 95 phần trăm số mẫu hoặc hơn.

Bây giờ đến con bò. Trong phép thử của bò, hà mã và cá voi, cặp đúng thắng trong 56 phần trăm số mẫu với gene sữa và 61 phần trăm với *BRCA1*. Cả hai gene gộp lại cho 72 phần trăm. Một nghìn mẫu khác sẽ cho nhiều hơn hoặc ít hơn một ít, lệch chừng một hai phần trăm. Vậy những chữ cái này nghiêng về một cặp mà ta biết là đúng nhờ bằng chứng khác, và chúng còn xa mới chắc chắn. Viết con số ấy ở nút là trung thực.

::: example ex:e1-13-one-vote-gene (Một cột có gánh nổi cả cây không?)
Lấy một gene bịa ra có 100 cột. Một cột bỏ phiếu cho một cặp, và không cột nào bỏ phiếu cho cặp khác. Cột duy nhất này vắng mặt trong một mẫu mới thường xuyên đến mức nào?

Mỗi lần rút trượt nó với xác suất $99/100$, và có 100 lần rút. Vậy xác suất trượt nó ở mọi lần rút là $0.99^{100} \approx 0.37$. Trong 37 trên 100 mẫu không có phiếu nào cả. Cặp ấy được độ ủng hộ khoảng 63 phần trăm, dù không cột nào chống lại nó. Một con số thấp có thể nghĩa là có mâu thuẫn, và cũng có thể nghĩa là có quá ít để dựa vào.
:::

## Điều con số không nói

Độ ủng hộ 99 phần trăm không phải là xác suất 99 phần trăm để nhánh ấy đúng. Nó nói rằng những chữ cái này nhất trí với nhau. Một chiếc đồng hồ chạy nhanh mười phút cũng nhất trí với chính nó mỗi lần bạn nhìn vào.

Các chữ cái có thể nhất trí về một nhánh sai. Nếu hai dòng ở xa nhau đều thay đổi nhanh, chúng tích lại nhiều chữ mới, và do ngẫu nhiên nhiều chữ trong số ấy giống nhau. Khi đó một gene dài hơn cho *nhiều* phiếu sai hơn và độ ủng hộ cao hơn. Vậy việc lặp lại các mẫu chỉ phòng một mối nguy, mối nguy có quá ít chữ cái. Để phòng mối nguy kia, người ta dùng những mô hình thay đổi tốt hơn, thêm những loài chia nhỏ một nhánh dài, và dùng những loại đặc điểm khác. Vì thế mà các bản sao trong hệ gene và những cổ chân từ Pakistan có giá trị lớn như vậy. Chúng không thể mắc cùng một sai lầm với gene sữa.

## Một gene có cây của riêng nó

Còn một lí do nữa khiến hai gene có thể không nhất trí, và nó hoàn toàn không phải là sai sót. Hãy quay lại các dòng con cháu ở Chương 7. Các bản sao của một gene trong một quần thể có cây gia đình riêng. Bây giờ hãy để quần thể này trở thành hai loài, rồi một trong hai lại thành hai, trong một thời gian ngắn. @fig:e1-13-gene-inside-species vẽ điều này cho ba loài đang sống.

::: figure fig:e1-13-gene-inside-species {fig=e1-13-gene-inside-species width=1 alt="Hai hình. Mỗi hình cho thấy một cây loài gồm những ống rộng màu xám kết thúc ở người, tinh tinh và khỉ đột; ống của người và ống của tinh tinh tách nhau sau cùng. Các đường mảnh bên trong ống cho thấy các bản sao của một gene. Trong hình a, đường của người và đường của tinh tinh gặp nhau bên trong ống chung của chúng, và đường của khỉ đột nhập vào ở dưới. Trong hình b, cả hai đường đi qua ống chung mà không gặp nhau, và trong quần thể cổ hơn, đường của tinh tinh gặp đường của khỉ đột trước."}
Một cây gene bên trong một cây loài. Các ống là các quần thể, và các đường mảnh là các bản sao của một gene. (a) Bản sao của người và của tinh tinh gặp nhau trước, giống như hai loài. (b) Chúng đi qua quần thể chung mà không gặp nhau, và ở thấp hơn, bản sao của tinh tinh gặp bản sao của khỉ đột trước.
:::

Hãy đi ngược theo các đường mảnh, từ các ngọn xuống. Trong hình (a), bản sao của người và bản sao của tinh tinh gặp nhau bên trong quần thể mà hai loài có chung. Trong hình (b), quần thể này đã giữ hai dạng của gene trong một thời gian dài. Hai bản sao đi qua nó mà không gặp nhau. Chúng xuống đến quần thể cổ hơn cùng với bản sao của khỉ đột. Ở đó, hai bản sao bất kì trong ba bản sao có thể gặp nhau trước. Một trong ba trường hợp là cặp đúng, và hai trong ba trường hợp là một cặp sai.

Chuyện này không hiếm. Khi hệ gene của khỉ đột được đọc, khoảng 30 phần trăm của nó xếp khỉ đột với người hoặc với tinh tinh, với hai phần xấp xỉ bằng nhau [@scally2012]. Cây loài vẫn được biết rõ, vì 70 phần trăm còn lại nhất trí về nó. Vậy cây từ một gene là một [[gene-tree>|cây gene]], còn cây của các quần thể là [[species-tree>|cây loài]]. Một gene có thể kể một câu chuyện thật về chính nó mà không phải là câu chuyện của loài. Ta cần nhiều gene, và hai cách xếp sai có phần bằng nhau cho ta thấy rằng ngẫu nhiên đã tác động.

::: principle prin:e1-13-many-genes (Nhiều gene cho một cây loài) {scope="những loài sinh sản với bạn tình và tách nhau trong một thời gian ngắn" evidence=ev:e1-13-lungfish lean="none: a rule of method that Volume E3 derives from a model of populations"}
Cây của một gene có thể khác cây của các loài, mà việc nghiên cứu không có sai sót nào. Càng nhiều gene nhất trí về một nhánh, và số phiếu của các đối thủ càng bằng nhau, thì nhánh ấy càng được ủng hộ tốt.
:::

::: check chk:e1-13-low-support
Một bài báo cho độ ủng hộ 52 phần trăm ở một nút và 100 phần trăm ở các nút khác. Nếu phải thận trọng, bạn sẽ vẽ gì ở nút yếu? Bạn sẽ làm việc gì tiếp theo?
:::

::: check chk:e1-13-fast-clock
Vì sao một gene dài hơn có thể làm tăng độ ủng hộ của một nhánh sai?
:::

::: check chk:e1-13-one-gene-differs
Ở một gene, các chữ của bạn gần với chữ của khỉ đột hơn là với chữ của tinh tinh. Điều này có nghĩa là cây loài sai không? Hãy giải thích bằng các ống.
:::
