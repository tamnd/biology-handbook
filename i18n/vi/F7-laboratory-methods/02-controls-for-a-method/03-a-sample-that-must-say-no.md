---
title: Một mẫu phải nói không
source: content/F7-laboratory-methods/02-controls-for-a-method/03-a-sample-that-must-say-no.md
source_hash: "7da477a4"
translator: agent:f7-ch02
reviewed_by: ""
---

Một sọc tối trên một tờ trắng, và dòng chữ bên dưới ghi "protein X". Sọc ấy làm sao biết tên mình? Nó không biết. Có người đã cho vào một phân tử được kì vọng là bám lấy protein X, rồi cho thêm một thứ làm phân tử ấy hiện ra. Sọc chỉ nói rằng một thứ đã bám vào một thứ.

Tập này theo một tuyên bố qua mọi chương của nó: *ở nấm men bánh mì, protein X tăng lên khi tế bào chuyển từ 25 °C sang 37 °C*. Protein X là một protein có thật, Hsp104, với khối lượng 102 kilodalton (kDa). Các vạch và các con số mà bạn sẽ thấy là ví dụ với số liệu tự đặt. Bức hình là của phép [[western-blot>|thấm protein (western blot)]], mà Chương 13, Kháng thể, giải thích. Ở đây bạn chỉ cần biết các lớp của nó.

## Hai lớp, hai cách để sai

Trước hết, các protein của tế bào được xếp theo kích thước và chuyển lên một tờ màng. Rồi người ta cho vào một [[antibody>|kháng thể]], một protein bám lấy một loại đích. Đó là *kháng thể thứ nhất*, và nó phải bám vào X. Nó không phát sáng. Vì thế một *kháng thể thứ hai* đến sau. Nó bám vào mọi kháng thể thứ nhất, và nó mang một enzyme nhỏ hay một chất màu nhìn thấy được. @fig:f7-02-three-nos vẽ các lớp ở phần (a).

*Cái gì được đo?* Ánh sáng của kháng thể thứ hai. *Cái gì được giả định?* Một chuỗi hai mắt xích: kháng thể thứ nhất ngồi trên X, và kháng thể thứ hai ngồi trên kháng thể thứ nhất. Mắt xích nào cũng có thể tự hỏng, nên mỗi mắt xích cần một đối chứng riêng.

::: mechanism mech:f7-02-from-light-to-name (Từ ánh sáng đến một cái tên)
1. Đúng như dự kiến, kháng thể thứ nhất bám vào X, kháng thể thứ hai bám vào kháng thể thứ nhất, và enzyme hay chất màu của nó cho ánh sáng.
2. Kháng thể thứ hai cũng có thể dính vào màng hay vào một protein của mẫu. Khi ấy có ánh sáng mà bên dưới không có kháng thể thứ nhất nào.
3. Kháng thể thứ nhất cũng có thể bám vào một protein Z khác có một mảng bề mặt giống như vậy. Máy ảnh chỉ thấy một sọc và không phân biệt được ba trường hợp.

::: figure fig:f7-02-three-nos {fig=f7-02-three-nos width=1 alt="Ba phần với các protein trên một tờ màng. Phần a: một kháng thể thứ nhất ngồi trên protein X và một kháng thể thứ hai mang đèn ngồi trên nó. Phần b: không có kháng thể thứ nhất, và một kháng thể thứ hai đã dính vào một protein khác. Phần c: không có X, và một kháng thể thứ nhất cùng kháng thể thứ hai của nó đã dính vào protein Z."}
Mỗi lớp có thể làm sai điều gì. (a) Cả phương pháp. (b) Không có kháng thể thứ nhất, cái gì sáng lên đều đến từ kháng thể thứ hai. (c) Tế bào mất gene thì không có protein X, nên cái gì sáng lên đều là thứ khác. Các phân tử không được vẽ đúng tỉ lệ.
:::
:::

## Dải chỉ có kháng thể thứ hai

Hãy bỏ kháng thể thứ nhất và làm đủ các bước còn lại. Thứ gì hiện ra bây giờ đều đến từ kháng thể thứ hai, hoặc từ màng. Nếu dải này sạch, kháng thể thứ hai không tự dính vào, và ánh sáng ở các dải khác cần có kháng thể thứ nhất.

Người ta thường đòi ở dải này nhiều hơn mức nó cho được. Nó không nói gì về mắt xích thứ nhất. Nếu kháng thể thứ nhất ngồi nhầm protein, dải không có nó vẫn sạch như thường. Hội Hoá mô (The Histochemical Society), nơi viết ra các quy tắc cho kiểu nhuộm này trên mô, gọi việc xem dải sạch như dấu hiệu rằng kháng thể thứ nhất đã đúng là một sai lầm nghiêm trọng [@hewitt2014].

## Chủng không có gene

Với mắt xích thứ nhất, bạn cần một mẫu có mọi thứ trừ X. Ở nấm men có thể có mẫu ấy: một chủng đã bị lấy mất [[gene>|gene]] của X. Tế bào của nó có mọi protein khác. Nếu kháng thể thứ nhất chỉ bám vào X, làn của chủng này trống ở đúng chỗ của X.

::: example ex:f7-02-lane-of-the-strain (Đọc làn trống)
Ví dụ với số liệu tự đặt có ba mẻ cấy của mỗi chủng ở mỗi nhiệt độ. Đây là các vạch ở 102 kDa, theo đơn vị mà trung bình của chủng thường ở 25 °C vào khoảng 100.

| Chủng | 25 °C | 37 °C |
| --- | --- | --- |
| thường | 100, 84, 114 | 297, 289, 319 |
| không có gene của X | 0, 1, 0 | 1, 0, 2 |

Hãy đọc hàng thứ hai trước. Số lớn nhất ở đó là 2, tại 37 °C. Vạch nhỏ nhất của tế bào thường khi ấm là 289. Vậy nhiều nhất là $2/289 = 0.007$ của vạch này, chưa đến một phần trăm, có thể là thứ khác chứ không phải X.

Giờ hãy hỏi hàng ấy không nói điều gì. Nó nói về độ cao 102 kDa. Một vạch ở độ cao khác, hay cùng kháng thể ấy trong tế bào chuột, cần một làn riêng.
:::

Làn này là tiếng "phải nói không" mạnh nhất của cả thí nghiệm, vì trong nó chỉ thiếu đúng một thứ. Nó cũng có chỗ yếu riêng. Việc mất gene có thể làm tế bào đổi khác, và một protein Z có thể biến mất cùng với X. Vì vậy người ta đọc làn này cùng với kích thước của vạch và, tốt nhất, cùng một kháng thể thứ hai loại khác nhắm vào một mảng khác của X. Chương 12, Can thiệp vào gene, kể có thể làm gì khi không lấy được một gene ra.

## Không xử lí, hay xử lí bằng không gì cả

Còn một mẫu nữa phải nói "không", đúng hơn là nói "vẫn như trước". Đó là mẻ cấy ở lại 25 °C. Thiếu nó, một vạch mạnh ở 37 °C chỉ là một vạch chứ không phải một sự tăng. Nó là [[control-group|nhóm đối chứng]] của Tập F4, và nó bắt được lời nói dối này: *từ trước đã thế rồi*.

Nó phải giống mẻ ấm ở mọi thứ trừ hơi ấm. Nếu tế bào ấm được chuyển sang môi trường mới còn tế bào mát thì không, hai thứ đã khác nhau. Mẻ "không xử lí" tốt nhất cũng được chuyển, lắc, li tâm và đông lạnh như mẻ kia, ở 25 °C.

::: check chk:f7-02-which-strip
Một bản thấm có một vạch ở 60 kDa bên cạnh vạch của X. Dải chỉ có kháng thể thứ hai thì sạch. Chủng không có gene vẫn có vạch ở 60 kDa. Mắt xích nào trong chuỗi bị hỏng?
:::

::: check chk:f7-02-clean-strip-claim
Một bài báo viết: "Kháng thể này đặc hiệu cho X, vì không thấy tín hiệu nào khi bỏ nó ra." Dải sạch cho thấy điều gì, và bạn sẽ đòi xem làn nào?
:::
