---
title: Tín hiệu trên nhiễu
source: content/F4-experiments-and-statistics/11-two-groups/01-signal-over-noise.md
source_hash: dcbcb9c2
translator: agent:f4-ch11
reviewed_by: ""
---

Hãy bắt đầu từ khoảng cách. Bạn có một nhóm điều trị và một nhóm đối chứng, bạn tính trung bình của mỗi nhóm, và bạn thấy trung bình điều trị nằm trên trung bình đối chứng một lượng nào đó. Lượng ấy, hiệu giữa hai trung bình, chính là toàn bộ cái bạn đặt ra để đo. Nó là hiệu ứng của phương pháp điều trị như dữ liệu cho thấy. Hãy gọi nó là tín hiệu. Phiền ở chỗ tín hiệu không bao giờ sạch. Dù phương pháp điều trị chẳng làm gì cả, hai trung bình vẫn khác nhau, vì các đơn vị trong một nhóm khác nhau, và cái may rủi của việc chia hàng cho mỗi nhóm một tập hơi khác. Vậy một khoảng cách tự nó không thể nói cho bạn rằng phương pháp điều trị có tác dụng. Bạn phải biết may rủi tự nó cho ra một khoảng cách lớn đến đâu, rồi đem so.

Cỡ của khoảng cách mà may rủi cho ra tùy thuộc một thứ: các nhóm trải rộng đến đâu. @fig:f4-11-signal-over-noise cho thấy vì sao. Cả hai ô đều có cùng khoảng cách giữa các trung bình. Bên trái hai nhóm chặt, mỗi điểm gần trung bình của chính nó, nên một khoảng cách rộng như thế khó đạt tới bằng may rủi: bạn phải rút, bởi tình cờ, một tập điều trị nằm gần như hẳn trên tập đối chứng. Bên phải hai nhóm trải rộng, các đám mây chồng lên nhau, và một khoảng cách rộng như thế dễ đạt: xáo trộn các điểm giữa các nhóm và bạn sẽ thường được một khoảng cách lớn ngang vậy bởi tình cờ. Cùng tín hiệu, khác nhiễu, khác phán quyết.

::: figure fig:f4-11-signal-over-noise {fig=f4-11-signal-over-noise width=0.95 alt="Hai ô, mỗi ô có một cột đối chứng và một cột điều trị gồm các điểm và một vạch ở mỗi trung bình, với khoảng cách giữa các trung bình được đánh dấu bằng một mũi tên cùng chiều cao ở cả hai. Ô bên trái mang tiêu đề mạnh, t lớn: cả hai cột đều chặt, các điểm của mỗi nhóm tụ sát trung bình của chúng, và khoảng cách rộng khoảng năm lần độ lệch chuẩn trong một nhóm, nên các điểm điều trị nằm hẳn trên các điểm đối chứng. Ô bên phải mang tiêu đề yếu, t nhỏ: cùng hai trung bình cách nhau cùng một quãng, nhưng mỗi cột trải rộng gấp khoảng tám lần, nên hai đám mây chồng lên nhau nhiều và khoảng cách chỉ là một phần nhỏ của độ tản mát. Một nhãn trong mỗi ô cho thống kê t, khoảng tám ở bên trái và khoảng một ở bên phải."}
Cùng một khoảng cách, cân trên hai độ trải khác nhau. Bên trái các nhóm chặt, khoảng cách rộng so với độ tản mát, và thống kê t lớn. Bên phải các nhóm trải rộng, khoảng cách nhỏ so với độ tản mát, và thống kê t gần một. Khoảng cách y hệt nhau ở cả hai; cái đổi là nhiễu mà nó được đọc trên nền đó.
:::

Điều này cho ta hình hài của cả phép kiểm định. Lấy tín hiệu, khoảng cách giữa các trung bình. Lấy nhiễu, một thước đo khoảng cách có thể lạc đi bao xa do tình cờ. Chia cái thứ nhất cho cái thứ hai. Kết quả là một con số thuần túy, không mang đơn vị bạn đã đo, nói cho biết bạn có bao nhiêu bề rộng nhiễu của khoảng cách.

::: definition def:f4-11-t-test (Phép kiểm định t)
Phép kiểm định t so các trung bình của hai nhóm bằng cách cân khoảng cách giữa chúng với độ trải bên trong chúng. Nó lập một con số, hiệu của các trung bình chia cho một thước đo khoảng cách ấy có thể lạc đi bao xa do tình cờ, rồi đọc con số đó trên một đường cong đã biết để tìm xem tình cờ cho ra một khoảng cách lớn ngang vậy bao lâu một lần. Một giá trị lớn là bằng chứng rằng hai nhóm khác nhau hơn mức may rủi; một giá trị nhỏ thì không.
:::

Có hai điều đáng ghim vào trí trước khi đến công thức. Thứ nhất, nhiễu trong khoảng cách không phải độ trải của các phép đo thô. Nó là độ trải của hiệu giữa hai trung bình, nhỏ hơn, và thu nhỏ khi các nhóm lớn lên. Một tản mát rộng của cây vẫn có thể cho một kết quả sắc nếu bạn đo đủ nhiều cây, vì trung bình của nhiều cái vững dù các cá thể tản ra. Phần sau dựng thước đo nhiễu này một cách cẩn thận, vì làm đúng nó là trái tim của phép kiểm định.

Thứ hai, phép kiểm định t đọc chính khoảng cách mà mắt bạn đọc trên một đồ thị. Trước khi tính bất cứ điều gì, hãy vẽ hai nhóm cạnh nhau, dưới dạng mọi điểm hoặc dưới dạng biểu đồ hộp, theo cách Chương 6 đã đặt ra. Bức tranh cho bạn thấy ngay liệu khoảng cách có nổi rõ trên độ tản mát hay lạc trong đó, và nó cảnh báo bạn về điều rắc rối mà một công thức không thấy được: một nhóm tách làm hai, một giá trị xa lẻ kéo một trung bình, một độ trải rộng hơn hẳn ở nhóm này so với nhóm kia. Phép kiểm định t đặt một con số lên cái đồ thị cho thấy. Nó không thay cho việc nhìn.

::: check chk:f4-11-which-stronger
Hai nghiên cứu mỗi cái tìm thấy một khoảng cách 2 xentimét giữa trung bình điều trị và trung bình đối chứng. Trong nghiên cứu thứ nhất mỗi nhóm trải khoảng 1 xentimét; trong nghiên cứu thứ hai mỗi nhóm trải khoảng 5 xentimét. Nghiên cứu nào cho bằng chứng mạnh hơn về một hiệu ứng thật, và vì sao?
:::
