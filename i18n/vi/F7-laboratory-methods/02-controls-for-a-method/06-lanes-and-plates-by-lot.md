---
title: Rút thăm chỗ cho làn và giếng
source: content/F7-laboratory-methods/02-controls-for-a-method/06-lanes-and-plates-by-lot.md
source_hash: "79d6b33b"
translator: agent:f7-ch02
reviewed_by: ""
---

Hãy nhìn một khay bánh vừa ra lò. Những chiếc ở rìa sẫm màu hơn. Không ai cho chúng một thứ bột khác. Chúng chỉ ở một chỗ khác.

Một đĩa 96 giếng cũng là một cái khay như thế. Nó có 8 hàng và 12 cột, và mỗi giếng giữ một giọt nhỏ chứa tế bào hay một hỗn hợp hoá chất. Khi đĩa nằm nhiều ngày trong tủ ấm, nước rời khỏi các giọt. Giếng ở rìa có nhiều không khí ở một phía hơn giếng ở giữa, nên khô nhanh hơn. Thứ còn lại trong giọt đậm lên, dù không ai thêm gì.

Người ta đã đo điều này trên tế bào sống. Morva Mansoury và cộng sự nuôi một loại tế bào trên đĩa trong ba ngày và so các giếng. Ở một nhãn đĩa, các giếng ngoài có hoạt tính thấp hơn các giếng giữa 35 phần trăm. Ở một nhãn khác là 16 phần trăm [@mansoury2021]. Họ đo hoạt tính chứ không đo lượng nước mất đi.

## Thói quen gây hại

Phần lớn mọi người đặt đối chứng ở cột đầu và cột cuối. Trông ngăn nắp, và sau này dễ tìm lại. Nhưng như thế mọi đối chứng đều nằm ở rìa.

::: example ex:f7-02-plate-edge (Nước trông như một hiệu ứng)
Một đĩa có $8 \times 12 = 96$ giếng. Khối bên trong có $6 \times 10 = 60$, nên $96 - 60 = 36$ giếng nằm ở rìa.

Giả sử, như một trường hợp tự đặt, một giếng ở rìa mất 10 phần trăm nước. Khi ấy chất tan trong nó đọc cao hơn theo hệ số
$$ 1/0.9 = 1.11 $$
Mọi giếng chứa cùng một dung dịch. *Không có* hiệu ứng nào để tìm.

*Theo thứ tự.* Các đối chứng chiếm cột 1 và cột 12, tức là 16 giếng, tất cả ở rìa. Chúng đọc 1,11. Các mẫu chiếm mười cột ở giữa, 80 giếng, trong đó 20 giếng ở rìa. Trung bình của chúng là
$$ (20 \times 1.11 + 60 \times 1.00)/80 = 1.03 $$
Vậy các mẫu dường như thấp hơn đối chứng theo tỉ số $1.03/1.11 = 0.93$, khoảng 7 phần trăm, và tất cả chỉ là nước.

*Rút thăm.* Mỗi giếng nhận thứ bên trong nó bằng cách rút thăm. Giờ các đối chứng có, tính trung bình, cùng tỉ lệ giếng rìa như các mẫu, $36/96 = 0.375$. Cả hai đọc trung bình
$$ 0.375 \times 1.11 + 0.625 \times 1.00 = 1.04 $$
Khác biệt giả đã biến mất.
:::

@fig:f7-02-plate-edge cho thấy cả hai đĩa.

::: figure fig:f7-02-plate-edge {fig=f7-02-plate-edge width=1 alt="Hai đĩa 8 hàng 12 cột với 36 giếng rìa được tô màu. Phần a: 16 đối chứng lấp đầy cột đầu và cột cuối; trung bình là 1,11 cho đối chứng và 1,03 cho mẫu. Phần b: các đối chứng nằm rải rác, sáu trong số đó ở rìa; cả hai trung bình đều là 1,04."}
Cùng 96 giếng ấy, vẽ hai lần, ví dụ với số liệu tự đặt. Các giếng tô màu nằm ở rìa và bị khô. Các trung bình dưới mỗi đĩa được tính từ các giếng đúng như đã vẽ. Trong lần rút này, sáu trong 16 đối chứng nằm ở rìa, bằng đúng mức trung bình của việc rút thăm.
:::

Rút thăm không chữa được chuyện khô nước. Rìa vẫn khô, và các số đọc tản mát hơn mức đáng có. Thứ mà rút thăm lấy đi là cái *trật tự* trong lỗi. Một lỗi giáng đều xuống mọi nhóm làm câu trả lời kém sắc nét. Một lỗi giáng xuống một nhóm làm câu trả lời sai.

*Rút thăm giả định điều gì?* Rằng có đủ giếng. Với bốn đối chứng, một lần rút vẫn có thể đặt ba cái ở rìa. Khi ấy bạn dùng công cụ thứ hai của Tập F4, [[blocking|chia khối]]. Trước hết cho mỗi nhóm cùng số giếng rìa, rồi rút thăm bên trong phần rìa và bên trong phần giữa. Có người bỏ trống rìa. Cách ấy tốn 36 trong 96 giếng, và nó không giúp gì trước những con dốc khác, như một cái tủ ấm hơn ở phía sau.

## Làn cũng có chỗ của nó

Một bản gel cũng có rìa. Dòng điện làm nó nóng lên, phần giữa có thể nóng hơn hai bên, và các vạch ở hai bên có thể tụt lại và cong đi. Chương 7, Điện di trên gel, sẽ trở lại với "nụ cười" này. Và khi chuyển lên màng, một bọt khí có thể để lại một mảng nhạt.

Vì vậy cách xếp giản đơn "mẻ mát bên trái, mẻ ấm bên phải" có một mối nguy. Phía bên phải có thể sáng hơn ở mọi làn. Hãy trộn chúng, chẳng hạn mát, ấm, ấm, mát, mát, ấm, tuỳ theo thăm rơi. Các tác giả vẫn được xếp lại các làn cho hình in, nếu họ nói rõ điều đó và cho xem cả tờ màng.

Thời gian cũng là một chỗ. Các mẫu được đọc lần lượt sẽ gặp một ngọn đèn già đi và một cái cột bẩn dần. Nếu mọi đối chứng đi trước, sự già đi trông như một hiệu ứng. Trong những lần chạy dài, thăm quyết định thứ tự, và cứ sau vài mẫu, người ta lại đo cùng một hỗn hợp. Nếu nó trôi, tất cả đều trôi.

*Người đọc đòi xem gì?* Một câu trong phần phương pháp: các mẫu được đặt ở đâu, và được đọc theo thứ tự nào? Nếu thiếu câu ấy, hãy hỏi.

::: check chk:f7-02-count-the-rim
Một đĩa nhỏ hơn có 4 hàng và 6 cột. Bao nhiêu giếng của nó nằm ở rìa? Rắc rối với rìa lớn hơn hay nhỏ hơn so với đĩa 96 giếng?
:::
