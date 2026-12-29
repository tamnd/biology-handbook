---
title: Bèo tấm trong cốc
source: content/F5-mathematical-models-in-biology/04-limits-to-growth/07-duckweed-in-a-dish.md
source_hash: "88dfcaf6"
translator: agent:f5-ch04
reviewed_by: ""
---

Bây giờ tới lượt bạn có một đường cong. Bạn cần mười cái cốc nhỏ, một bậu cửa sổ và vài cánh bèo xanh từ cái ao gần nhất. Ở Tập F1, có thể bạn đã xem bèo tấm nhân đôi. Ở đây bạn để nó chạy tới giới hạn của nó.

::: lab lab:f5-04-duckweed (Bèo tấm khi đông và khi thưa) {kind=home kit=kitchen hazard=1 minutes=20 days=24 replicates=5 control="năm cốc có cùng loại bèo, cùng nước và cùng ánh sáng, được tỉa về 5 cánh mỗi khi chạm 20, nên không bao giờ chen chúc" people=none}
*Câu hỏi.* Tăng trưởng của mỗi cánh bèo có giảm khi cốc đầy dần không, và bạn có đọc được $r$ và $K$ từ chính số đếm của mình không?

*Dự đoán của bạn.* Hãy viết ra hai con số trước khi bắt đầu: cuối cùng một cốc đông sẽ có bao nhiêu cánh bèo, và ngày nào nó có một nửa số ấy.

::: safety
Hãy đứng trên nền chắc khi vớt bèo, và đừng bao giờ với tay ra trên chỗ nước sâu. Trẻ em đi cùng người lớn. Nước ao có thể có mầm bệnh, nên hãy băng kín vết thương hở, rửa tay sau mỗi lần đếm, và để các cốc xa thức ăn và xa trẻ nhỏ. Không ăn thứ gì từ bài thực hành này.
:::

*Bạn cần.* Mười cái cốc như nhau, rộng 3 tới 4 cm, chẳng hạn hũ sữa chua nhỏ hay cốc đựng trứng. Một nắm bèo tấm mọc gần chỗ bạn, hoặc mua ở cửa hàng cá cảnh. Nước từ chính cái ao ấy, lọc qua một miếng vải. Một cái thìa, giấy và bút, và một cửa sổ sáng mà không có nắng trưa gắt.

*Các bước.*

1. Đổ nước vào mười cốc tới cùng một độ cao, khoảng 3 cm, và vạch dấu mực nước. Đánh số các cốc.
2. Thả vào mỗi cốc 5 cánh bèo khoẻ. Mỗi đĩa xanh tính là một cánh, kể cả những cánh nhỏ còn dính vào cánh mẹ. Bốc thăm xem năm cốc nào là cốc *đông* và năm cốc nào là cốc *tỉa thưa*.
3. Xếp các cốc thành một hàng, đông và tỉa thưa xen kẽ. Mỗi lần đếm, dời mỗi cốc sang một chỗ, để cốc nào cũng nhận ánh sáng như nhau.
4. Cứ hai ngày đếm tất cả cánh bèo một lần, trong 24 ngày. Khi có nhiều cánh, một tấm ảnh chụp từ trên xuống sẽ giúp bạn. Đừng đếm những cánh trắng hay nâu. Châm nước sạch tới vạch.
5. Với cốc tỉa thưa, hãy ghi số đếm trước. Khi số ấy là 20 hay nhiều hơn, vớt bớt ra cho tới khi còn 5 cánh, và ghi lại rằng bạn đã làm thế.

*Phân tích.* Với mỗi quãng hai ngày, lấy trung bình của năm cốc đông ở đầu quãng và ở cuối quãng. Chia lượng thay đổi cho trung bình của hai số ấy và cho 2 ngày. Đó là tăng trưởng của mỗi cánh bèo trong một ngày. Làm như thế với các cốc tỉa thưa. Vẽ nó theo số cánh bèo trung bình, như ở @fig:f5-04-yeast-per-head, rồi kẻ một đường thẳng bằng mắt. Đọc $r$ ở bên trái và $K$ ở mức không tăng trưởng.

*Điều gì có thể sai.* Những số đếm trên 100 dễ lệch 5 cánh, nên hãy đếm hai lần. Những cánh nằm chồng lên nhau thì bị che. Một tuần ấm làm $r$ tăng ở mọi cốc, và các cốc tỉa thưa cho thấy điều đó. Nước đã cạn chất khoáng làm mọi cánh bèo chậm lại, dù đông hay không. Nếu các cốc tỉa thưa cũng chậm lại thì chen chúc không phải là nguyên nhân.

*Bỏ đi.* Đừng đổ bèo hay nước trở lại bất kì ao, suối hay bể cá nào, kể cả nơi bạn đã lấy chúng. Trải bèo lên giấy ngoài nắng cho tới khi khô, rồi bỏ vào thùng rác. Đổ nước lên đất hoặc vào bồn cầu.

*Tiếp theo.* Khi kết thúc, lấy các cốc đông và thay toàn bộ nước, giữ nguyên số cánh bèo. Nếu bèo lớn trở lại, nước là giới hạn. Nếu không, hãy nghĩ tới ánh sáng và chỗ.
:::

Chưa có ai làm bài thực hành này với bộ dụng cụ của chúng tôi. Vì vậy các chấm ở @fig:f5-04-lab-fit là số liệu mô phỏng: một máy tính cho cánh bèo nảy chồi ngẫu nhiên trong mười cốc và thêm một sai số nhỏ vào mỗi lần đếm. Các chấm của bạn sẽ tản ra theo cách khác, và chính các chấm của bạn mới đáng kể.

::: figure fig:f5-04-lab-fit {fig=f5-04-lab-fit width=1 alt="Hai đồ thị của số liệu mô phỏng. Hình a: số cánh bèo trung bình trong một cốc chen chúc theo ngày, 13 chấm từ 5 ở ngày 0 tới khoảng 128 từ ngày 20 trở đi. Một đường chữ S nằm ngang dần ở 132, và một đường đứt nét không giới hạn ra khỏi đồ thị trước ngày 12. Hình b: tăng trưởng của mỗi cánh bèo mỗi ngày theo số cánh bèo trung bình. Mười hai chấm đặc hạ từ 0,28 ở bên trái xuống gần không ở 128, dọc theo một đường thẳng từ 0,31 tới không ở 132. Mười hai chấm rỗng, các cốc tỉa thưa, ở lại bên trái trong khoảng 0,15 tới 0,32."}
Số liệu mô phỏng cho bài thực hành, không phải một kết quả. (a) Trung bình của năm cốc đông. Đường liền là đường cong logistic với $r = 0.31$ mỗi ngày và $K = 132$, đường đứt nét không có giới hạn. (b) Tăng trưởng của mỗi cánh bèo theo số cánh bèo, trong các cốc đông (chấm đặc) và trong các cốc tỉa thưa (chấm rỗng).
:::

Trong các cốc mô phỏng, đường thẳng cho $r = 0.31$ mỗi ngày và $K = 132$. Chúng tôi biết các giá trị thật, vì đã tự đưa chúng vào máy: 0,33 và 130. Vậy một bài thực hành ở nhà với mười cái cốc có thể tìm ra cả hai con số, sai chừng 6 phần trăm trở lại, nếu cánh bèo tuân theo quy luật. Bèo thật có tuân theo hay không là câu hỏi của bạn, và các cốc tỉa thưa trả lời nó. Các chấm của chúng ở lại trên cao suốt 24 ngày, vì chúng không bao giờ đông. Nếu không có giới hạn, mỗi cốc đông hẳn đã có khoảng 8 500 cánh bèo.

::: check chk:f5-04-thinned-cups
Giả sử trong tuần thứ ba, các cốc tỉa thưa của bạn chậm lại nhiều như các cốc đông. Bạn kết luận gì, và bạn thay đổi gì trong lần làm sau?
:::
