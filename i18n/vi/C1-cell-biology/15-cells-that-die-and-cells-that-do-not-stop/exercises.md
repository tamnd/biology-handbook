---
title: Bài tập
source: content/C1-cell-biology/15-cells-that-die-and-cells-that-do-not-stop/exercises.md
source_hash: 3bf7323a
translator: agent:vi-c1-15
reviewed_by: ""
---

Một ngôi sao nghĩa là một bài ngắn, và ba ngôi sao nghĩa là một dự án nhỏ. Hãy viết các con số cùng đơn vị của chúng, và hỏi về mỗi kết quả: điều này có thể đúng với một cơ thể sống không?

::: exercise exr:death-is-good {level=1 kind=context}
Một người bạn nói: "Nếu tế bào đang chết trong cơ thể tôi, hẳn phải có điều gì đó không ổn." Hãy trả lời trong ba câu. Nói đâu là trường hợp của phần lớn cái chết tế bào, nêu một ví dụ dựng nên cơ thể, và gọi tên loại chết duy nhất thật sự báo hiệu tổn hại.
:::

::: exercise exr:per-second {level=1 kind=computation}
Một người lớn tham chiếu tạo khoảng 330 tỉ tế bào mới mỗi ngày [@sender2021], và tổng số tế bào giữ nguyên ổn định.

1. Mỗi ngày cơ thể mất bao nhiêu tế bào?
2. Mỗi giây có bao nhiêu tế bào chết? Một ngày có 86.400 giây.
3. Trong khoảng thời gian bạn đọc câu này, chẳng hạn 10 giây, khoảng bao nhiêu tế bào của bạn đã chết?
:::

::: exercise exr:duck-and-hand {level=1 kind=context}
Một con vịt có bàn chân có màng còn bạn có bàn tay ngón rời. Cả hai khởi đầu là một tấm phẳng gồm các tế bào với các ngón được vẽ sẵn bên trong. Hãy giải thích, theo các ý tưởng của chương này, điều gì đã làm hai cái kết thúc khác nhau. Những tế bào nào phải làm gì, trong mỗi trường hợp?
:::

::: exercise exr:name-the-death {level=1 kind=context}
Với mỗi trường hợp dưới đây, hãy nói nó là cái chết có trật tự hay cái chết do tổn thương, và nêu một đặc điểm duy nhất quyết định điều đó.

1. Một tế bào bị nghiền, phình lên, vỡ ra, và các tế bào quanh nó nổi lên một báo động.
2. Một tế bào co lại, cắt DNA của nó thành những mảnh đều nhau, tự bọc mình vào các gói niêm kín, và một láng giềng lặng lẽ nuốt chúng.
3. Một tế bào có DNA hỏng không thể sửa nhận một tín hiệu từ bên trong và tự tháo rời mình theo trật tự.
:::

::: exercise exr:read-turnover {level=1 kind=data}
@fig:exr-turnover-shares cho thấy phần đóng góp vào sự thay mới tế bào hằng ngày cho bốn nhóm tế bào. Các phần được làm tròn từ một phép đếm đã công bố [@sender2021].

1. Nhóm nào là phần lớn nhất, và nó chiếm khoảng bao nhiêu phần của toàn bộ?
2. Cơ thể tạo khoảng 330 tỉ tế bào mỗi ngày. Khoảng bao nhiêu trong số đó là hồng cầu?
3. Não không được vẽ. Hãy nêu một lí do vì sao nó góp gần như không gì vào số đếm hằng ngày.
:::

::: figure fig:exr-turnover-shares {fig=c1-15-exr-turnover-shares width=0.65 alt="Một biểu đồ cột với bốn cột cho thấy phần đóng góp vào sự thay mới tế bào hằng ngày. Hồng cầu 65 phần trăm, các tế bào máu khác 21 phần trăm, lớp lót ruột 12 phần trăm, da và phần còn lại 2 phần trăm."}
Phần đóng góp vào sự thay mới tế bào hằng ngày, cho bài tập @exr:read-turnover.
:::

::: exercise exr:lifetime-count {level=2 kind=estimation}
Một người lớn tham chiếu mất khoảng 330 tỉ tế bào mỗi ngày.

1. Hãy ước lượng một người mất và thay bao nhiêu tế bào trong 80 năm. Nêu mọi phép làm tròn mà bạn dùng.
2. Một người có khoảng 30 nghìn tỉ tế bào tại bất kì thời điểm nào [@sender2021]. Hãy chia câu trả lời của bạn cho con số này. Kết quả có nghĩa gì bằng lời lẽ bình thường?
:::

::: exercise exr:red-cell-factory {level=2 kind=computation}
Khoảng 65 phần trăm của sự thay mới hằng ngày gồm 330 tỉ tế bào là hồng cầu [@sender2021].

1. Mỗi ngày cơ thể tạo bao nhiêu hồng cầu?
2. Một hồng cầu sống khoảng 120 ngày. Hãy dùng ý tưởng của @def:cell-turnover để ước lượng cơ thể giữ bao nhiêu hồng cầu tại một thời điểm.
3. Hãy so câu trả lời của bạn với tổng số 30 nghìn tỉ tế bào. Việc hồng cầu chiếm một phần lớn số đếm tế bào của cơ thể có vẻ hợp lí không? Hãy nói vì sao.
:::

::: exercise exr:why-several {level=2 kind=context}
Ung thư thường cần vài lỗi chồng lên nhau trong một dòng tế bào, chứ không phải một lỗi.

1. Hãy giải thích, dùng ý tưởng về các điểm kiểm tra từ Chương 13, vì sao mất một kiểm soát thường chưa đủ để một tế bào chạy mất.
2. Giả sử mỗi lỗi hiếm trong một tế bào bất kì trong một năm. Vì sao việc chồng vài lỗi lại làm ung thư có khả năng xảy ra cao hơn khi người ta sống càng lâu? Một lập luận chỉ bằng lời là đủ.
:::

::: exercise exr:attributable {level=2 kind=data}
Một nghiên cứu ở Vương quốc Anh thấy rằng khoảng 38 phần trăm số ca ung thư trong một năm có thể quy cho các yếu tố nguy cơ đã biết, yếu tố lớn nhất trong một loại là hút thuốc lá ở khoảng 15 phần trăm [@brown2018].

1. Bao nhiêu phần số ca không thể gắn với một nguyên nhân đã biết?
2. Một người hỏi: "Nghiên cứu nói 38 phần trăm. Vậy có nghĩa là ung thư của chính tôi có 38 phần trăm khả năng đến từ một nguyên nhân đã biết không?" Hãy giải thích vì sao cách đọc này sai.
3. Vì sao một con số của quần thể như con số này không thể nói điều gì đã khởi phát bệnh của bất kì một người nào?
:::

::: exercise exr:worm-mutants {level=2 kind=data}
Ở con giun *Caenorhabditis elegans*, 131 trong 1090 tế bào thân được tạo ra trong quá trình phát triển bình thường chết đi [@metzstein1998]. Dưới đây là các kết quả giả định cho ba nhóm giun.

| Nhóm | Gene bị đổi | Số tế bào chết |
| --- | --- | --- |
| A | không | 131 |
| B | một gene chết bị phá | 0 |
| C | một gene sống sót bị phá | hơn 131 |

1. Nhóm B cho bạn biết gì về việc các cái chết có cần những gene hoạt động hay không?
2. Nhóm C cho bạn biết gì về vai trò của gene sống sót?
3. Vì sao việc số đếm bình thường đúng bằng 131 ở mọi con giun, chứ không phải một con số khác mỗi lần, lại có ích?
:::

::: exercise exr:hela-consent {level=3 kind=context}
Hãy đọc lại @case:hela. Nó là lịch sử và đạo đức, không phải lời khuyên y khoa, và bạn không nên đưa ra lời khuyên nào.

1. Hãy nêu hai điều đã được làm mà Henrietta Lacks không hề hay biết hoặc không đồng thuận.
2. Các tế bào đã làm điều tốt lớn cho khoa học. Điều tốt đó có giải quyết câu hỏi liệu việc lấy chúng là đúng hay không? Hãy nêu lí lẽ của bạn trong một đoạn ngắn.
3. Hãy viết một quy tắc, trong một câu duy nhất, mà bạn nghĩ nên chi phối việc dùng tế bào của một người trong nghiên cứu. Rồi nêu một trường hợp mà quy tắc của bạn không bao quát tốt.
:::

::: exercise exr:turnover-time {level=3 kind=estimation}
Một người lớn tham chiếu có khoảng 30 nghìn tỉ tế bào và thay mới khoảng 330 tỉ mỗi ngày [@sender2021].

1. Nếu mọi tế bào đều thay mới với cùng tốc độ, phải mất bao lâu để thay hết chúng?
2. Thực ra một số tế bào thay mới trong vài ngày và một số không bao giờ. Hãy giải thích làm sao cả hai điều này có thể cùng đúng một lúc với câu trả lời của bạn ở phần 1.
3. Một người bạn kết luận: "Vậy cứ vài tháng tôi lại là một con người hoàn toàn mới." Hãy nói điều này đúng theo nghĩa nào và sai theo nghĩa nào.
:::

::: exercise exr:leaf-watch {level=3 kind=context}
Hãy lập kế hoạch cho quan sát thực địa của @fld:autumn-leaves thành một nghiên cứu nhỏ, chứ không chỉ là một lần ngắm.

1. Hãy chọn một câu hỏi mà bạn có thể trả lời bằng cách quan sát, ví dụ liệu hai cây khác loại có rụng lá vào cùng những ngày hay không.
2. Hãy nói bạn sẽ ghi lại gì, bao lâu một lần, và trong bao lâu.
3. Hãy nêu một điều, ngoài một chương trình bên trong cây, có thể làm đổi các ngày, và nói bạn sẽ phân biệt nó với chương trình ra sao.
:::
