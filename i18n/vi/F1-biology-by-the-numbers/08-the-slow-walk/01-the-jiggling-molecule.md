---
title: Phân tử lung lay
source: content/F1-biology-by-the-numbers/08-the-slow-walk/01-the-jiggling-molecule.md
source_hash: 2d9ce711
translator: agent:f1-ch08
reviewed_by: ""
---

Hãy dõi theo một phân tử trong nước. Nó trôi một quãng ngắn, bị một láng giềng đập vào, đổi hướng, lại bị đập, và đi tiếp. Mỗi cú đẩy đến từ một phân tử nước nhỏ đến mức không thể thấy, và các cú đẩy không đồng thuận. Ở một khoảnh khắc có vài cú đập từ bên trái nhiều hơn bên phải, nên phân tử di chuyển sang phải; một lát sau sự mất cân bằng chỉ sang hướng khác. Phân tử không có cảm giác về hướng và không có động cơ của riêng nó. Đường đi của nó là một [[random-walk>]]: một chuỗi các bước ngắn, mỗi bước theo một hướng do may rủi định đoạt, không nhớ gì về bước trước.

Bạn có thể chơi cuộc đi bộ ấy bằng một đồng xu. Hãy đứng trên một vạch ở số không. Mặt ngửa là một bước sang phải, mặt sấp là một bước sang trái. Tung mười lần và đánh dấu nơi bạn dừng. Rồi bắt đầu lại ở số không. Sau vài vòng hai điều nổi lên. Bạn dừng ở bên phải thường cũng xấp xỉ bên trái, nên không có sự trôi về một phía. Và bạn gần như không bao giờ kết thúc cách điểm xuất phát đủ mười bước. Các bước triệt tiêu nhau thường hơn là cộng lại.

Sự lan ra mà bạn nhận được là [[diffusion>]]: một sự lan ra đến từ chuyển động ngẫu nhiên và không từ gì khác. Hãy nhỏ một giọt mực vào nước tĩnh và nó loang ra thành một đám mây mềm, không có dòng chảy nào mang nó đi. Mỗi phân tử mực đang đi cuộc đi đồng xu trong ba chiều, và đám mây là cả đám đông các cuộc đi được nhìn cùng một lúc. Mực không đẩy ra ngoài. Nó không có lực nào để đẩy. Nó lan ra vì có nhiều cách để nằm trải rộng hơn là để ở lại một điểm.

## Phân tử ở đâu sau nhiều bước?

Hỏi một người đi bộ kết thúc ở đâu thì không ai nói được. May rủi định đoạt từng bước. Nhưng hỏi một đám đông lớn những người đi bộ kết thúc ở đâu, tính trung bình, thì câu hỏi có một câu trả lời gọn gàng. Trung bình thường của các điểm kết thúc chẳng giúp gì: những người đi bộ trải đều sang trái và sang phải, nên các số dương và số âm triệt tiêu và trung bình bằng không. Trung bình nói rằng đám đông vẫn ở giữa quanh điểm xuất phát, điều ấy đúng mà không cho bạn biết gì về sự lan ra.

Vậy hãy đo sự lan ra theo một cách khác. Hãy bình phương khoảng cách của mỗi người đi bộ so với điểm xuất phát trước, vì một bình phương không bao giờ âm, rồi lấy trung bình. Đây là [[mean-square-displacement>]], viết là $\langle x^2\rangle$. Nó tăng khi cuộc đi tiếp diễn, và nó là thước đo đúng cho đám đông đã đi được bao xa. Khoảng cách điển hình của một người đi bộ so với điểm xuất phát là căn bậc hai của nó.

@fig:f1-08-random-walk cho thấy một đám đông những người đi bộ sau 1, 4 và 16 bước. Hãy nhìn đám mây lớn lên. Bốn lần số bước không làm nó rộng gấp bốn lần. Nó làm nó rộng gấp đôi. Mười sáu lần số bước làm nó rộng gấp bốn lần. Bề rộng tăng theo căn bậc hai của số bước, bởi bình phương trung bình tăng theo kịp số bước và bề rộng là căn bậc hai của nó.

::: figure fig:f1-08-random-walk {fig=f1-08-random-walk width=0.95 alt="Ba khung tròn cạnh nhau, mỗi khung cho thấy nhiều đường gấp khúc mảnh đều bắt đầu từ một chấm ở giữa. Trong khung thứ nhất, sau 1 bước thời gian, các điểm cuối tạo thành một vòng chặt sát tâm. Trong khung thứ hai, sau 4 bước, các điểm cuối tạo thành một đám mây rộng khoảng gấp đôi. Trong khung thứ ba, sau 16 bước, đám mây rộng khoảng gấp bốn lần khung thứ nhất. Mười sáu lần số bước làm đám mây rộng gấp bốn lần, không phải mười sáu lần, bởi bề rộng tăng theo căn bậc hai của số bước."}
Nhiều phân tử đi ngẫu nhiên từ một điểm xuất phát, sau 1, 4 và 16 bước thời gian. Mười sáu lần số bước cho một đám mây chỉ rộng gấp bốn lần, bởi bốn là căn bậc hai của mười sáu. Một đường được vẽ đậm hơn: hãy xem nó cắt chính vệt của mình và quặt lại bao nhiêu lần.
:::

Sự tăng theo căn bậc hai là toàn bộ bất ngờ của chương, kể bằng hình. Một người đi bộ đã bước một trăm bước, tính trung bình, chỉ cách nơi mình bắt đầu mười bước-dài, không phải một trăm. Cuộc đi phí phần lớn công sức đi lại lối cũ. Mục tiếp theo biến số bước ấy thành số giây.

## Làm sao ta biết các hạt bị các phân tử đá?

Einstein đưa ra lí thuyết năm 1905, nhưng một lí thuyết không phải là một phép đo. Phép thử đến từ Jean Perrin, người quan sát từng hạt run rẩy và biến sự lang thang của chúng thành một phép đếm các phân tử nhỏ đến mức không thể thấy.

::: evidence ev:f1-08-perrin (Các phân tử vô hình có gây ra sự lung lay không?)
*Câu hỏi.* Sự run rẩy của một hạt lơ lửng có phải là bước đi ngẫu nhiên mà lí thuyết của Einstein mô tả, do va chạm với các phân tử gây ra?

*Phương pháp.* Perrin làm các hạt nhựa gamboge đều cùng một cỡ, quan sát chúng qua một kính hiển vi, và đánh dấu vị trí của một hạt ở các nhịp đều của một chiếc đồng hồ. Ông đo các hạt lang thang bao xa khỏi điểm xuất phát trong một thời gian định sẵn, với nhiều hạt [@perrin1909].

*Đối chứng.* Ông đối chiếu kết quả với cỡ của các hạt và nhiệt độ của nước, điều mà lí thuyết cũng gắn với sự lang thang. Ông còn đối chiếu nó với những con đường khác đến cùng một phép đếm, như sự thưa dần của các hạt theo độ cao.

*Kết quả.* Bình phương trung bình của sự lang thang tăng theo kịp thời gian, như bước đi ngẫu nhiên đòi hỏi. Từ độ lớn của cuộc lang thang Perrin tìm ra số phân tử trong một mol, khoảng $6 \times 10^{23}$, và nhiều phương pháp đồng thuận [@perrin1909].

*Loại trừ.* Nó loại trừ việc sự lung lay là một dòng chảy, một rung của giá kính, hay một hiệu ứng của sự sống. Hạt bị các phân tử xô đẩy, và các phân tử là có thật và đếm được.

*Còn bỏ ngỏ.* Các hạt Perrin quan sát lớn hơn một protein rất nhiều. Nên con số đo được là phép đếm phân tử, không phải hệ số khuếch tán của một phân tử nhỏ bên trong một tế bào, thứ được đo theo cách khác.
:::

::: check chk:f1-08-coin-walk
Bạn chơi cuộc đi đồng xu và kết thúc ba bước sang phải. Một người bạn nói đồng xu bị lệch về mặt ngửa. Người bạn ấy có đúng không? Bạn cần thấy gì qua nhiều vòng để gọi đồng xu là bị lệch?
:::

::: check chk:f1-08-why-square
Trung bình thường của các điểm kết thúc của một đám đông những người đi bộ ngẫu nhiên bằng không, thế mà những người đi bộ lan ra. Vì sao bình phương mỗi khoảng cách trước khi lấy trung bình lại cho một thước đo không bằng không?
:::
