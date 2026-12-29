---
title: Một mất mát so với tốc độ bình thường
source: content/E4-the-history-of-life/08-shells-and-the-first-great-loss/06-a-loss-against-the-normal-rate.md
source_hash: "ffe6e549"
translator: agent:e4-ch08
reviewed_by: ""
---

Năm 1982 David Raup và John Sepkoski ở Chicago vẽ một đồ thị của những mất mát. Họ có một danh sách các họ động vật biển, với kì đầu tiên và kì cuối cùng mà mỗi họ được tìm thấy. Với mỗi kì, họ tính xem bao nhiêu họ biến mất trong một triệu năm. Phần lớn các kì nằm trong một dải thấp. Vài điểm đứng trên dải ấy, và điểm cổ nhất trong số đó là cuối kỉ Ordovic [@raup1982]. Dải ấy không nằm ở số không, vì lúc nào cũng có những họ biến mất. Khi nào một mất mát bình thường trở thành một mất mát lớn?

## Mất mát là bình thường

Hãy lấy một loài động vật biển có vỏ. Theo một ước tính thường dùng, trung bình nó tồn tại chừng 11 triệu năm, rồi nó mất [@harper2024]. Vậy trong một thế giới mà mỗi loài tồn tại trung bình 11 triệu năm, cứ mỗi triệu năm có khoảng một trên mười một loài biến mất.

::: example ex:e4-08-one-in-eleven (Mất mát bình thường, và đợt thứ nhất)
Một trên mười một là $1/11 = 0.09$, tức 9 phần trăm trong một triệu năm. Đợt thứ nhất của mất mát lớn lấy đi các loài với tốc độ trung bình 8,4 phần trăm trong 100 000 năm [@zhang2025b]. Một phần mười thời gian đã lấy đi gần cùng một phần. Vậy đợt thứ nhất chạy nhanh khoảng mười lần tốc độ bình thường của ước tính này. Đợt thứ hai, với 71,6 phần trăm trong 100 000 năm, nhanh hơn đợt thứ nhất hơn tám lần.
:::

Sự hao mòn bình thường được gọi là nền ([[background-extinction-rate>|tốc độ tuyệt chủng nền]]). Một mất mát được coi là *lớn* khi nó vượt xa nền, đánh vào nhiều nhóm cùng lúc, và được thấy trên cả thế giới ([[mass-extinction>|tuyệt chủng hàng loạt]]). Tập E18 bàn đầy đủ về chủ đề này. Ở đây ta học cách so sánh.

## Điền vào một bảng

Một số chi bước vào kì Katian từ một kì trước đó. Trong số ấy, một số có lần tìm thấy cuối cùng trong kì Katian, còn những chi khác đi tiếp. Phần bị mất là số thứ nhất chia cho số chi bước vào. Chúng tôi bỏ ra những chi chỉ được biết từ một kì.

Các số đếm lấy từ Paleobiology Database [@pbdbgenera2026]. Hãy che hai cột cuối và tự tính chúng.

| Kì, cổ nhất trước | Độ dài (triệu năm) | Số chi bước vào | Tìm thấy lần cuối ở đây | Phần bị mất | Mất mát mỗi triệu năm |
| --- | --- | --- | --- | --- | --- |
| Sandbian | 5,4 | 1 290 | 279 | 21,6 phần trăm | 4,0 phần trăm |
| Katian | 7,6 | 1 514 | 697 | 46,0 phần trăm | 6,1 phần trăm |
| Hirnantian | 2,1 | 1 097 | 203 | 18,5 phần trăm | 8,8 phần trăm |
| Rhuddanian | 2,6 | 950 | 51 | 5,4 phần trăm | 2,1 phần trăm |

Dòng Katian được tính như sau: $697/1{,}514 = 0.460$, và $46.0/7.6 = 6.1$. Xét theo phần bị mất, Katian trông tệ gấp hơn hai lần Hirnantian. Nhưng Katian dài 7,6 triệu năm, còn Hirnantian 2,1. Chia cho thời gian, thứ tự đảo lại. Bây giờ bạn trả lời được câu hỏi thứ hai của phần "Dự đoán": hãy hỏi mỗi kì dài bao lâu, rồi mới so sánh.

::: principle prin:e4-08-equal-time (So sánh các mất mát trên thời gian bằng nhau) {scope="Các số đếm lần tìm thấy cuối cùng trong những khoảng dài ngắn khác nhau. Nó cho một tốc độ trung bình và giấu các đợt bên trong một khoảng. Nó cần những niên đại mịn hơn sự kiện." evidence=ev:e4-08-coarse-dates lean="none: a rule for reading counts, not a statement of mathematics"}
Phần các loại bị mất nói rất ít nếu thiếu thời gian mà nó cần. Hãy chia phần ấy cho độ dài của khoảng thời gian, và so nó với cùng con số ấy ở những khoảng bình thường của cùng một kiểu đếm.
:::

Trong @fig:e4-08-loss-rate, mỗi cột có bề rộng là độ dài của kì và chiều cao là mất mát mỗi triệu năm. Vậy diện tích của cột là phần bị mất.

::: figure fig:e4-08-loss-rate {fig=e4-08-loss-rate width=1 alt="Một biểu đồ cột về số chi bị mất, tính bằng phần trăm mỗi triệu năm, theo tuổi từ 477 đến 433 triệu năm trước. Chín cột đứng cạnh nhau, mỗi cột rộng bằng kì của nó: Floian 4,2, Dapingian 2,4, Darriwilian 3,2, Sandbian 4,0, Katian 6,1, Hirnantian 8,8, Rhuddanian 2,1, Aeronian 2,1, Telychian 3,2. Cột Hirnantian cao nhất và hẹp, còn cột Katian bên cạnh thấp hơn và rộng. Cả hai được vẽ bằng màu sẫm hơn."}
Số chi bị mất trong chín kì, từ các số đếm của Paleobiology Database [@pbdbgenera2026]. Chiều cao: phần trăm bị mất trong một triệu năm. Bề rộng: độ dài của kì. Diện tích: phần bị mất trong cả kì.
:::

## Mất mát lớn đã đi đâu?

Các bài tổng quan nói rằng 40 phần trăm số chi bị mất ở cuối kỉ Ordovic. Dòng Hirnantian của chúng ta nói 18,5 phần trăm. Tốc độ của nó chỉ gấp 1,4 lần kì trước đó, chứ không phải mười lần. Mất mát lớn có phải là một huyền thoại?

::: evidence ev:e4-08-coarse-dates (Vì sao mất mát lớn trông nhỏ trong phép đếm này?)
*Câu hỏi.* Mất mát đã chừa lại phần lớn các chi, hay cách đếm đã giấu nó đi?

*Phương pháp.* So các niên đại thô và các niên đại mịn của cùng một sự kiện.

*Quan sát.* Trong cơ sở dữ liệu, nhiều hoá thạch chỉ được định tuổi đến một kì. Đợt thứ nhất rơi sát vạch giữa Katian và Hirnantian. Một chi chết trong đợt này có lần tìm thấy cuối cùng ở kì Katian nếu các lớp trên cùng bị thiếu, chẳng hạn ở nơi biển đã rút. Trong các phép đếm theo những lát mịn, mất mát nằm gọn trong chưa đến nửa triệu năm [@zhang2025b].

*Kết quả.* Một phần của mất mát lớn được ghi vào kì Katian. Hai cột Katian và Hirnantian cùng nhau chứa nó, và độ dài của các kì dàn mỏng nó ra.

*Loại trừ.* Điều này không có nghĩa là không có gì xảy ra. Hai cột cao nhất trong chín cột đứng cạnh nhau, vào đúng thời gian mà các niên đại mịn đặt hai đợt.

*Còn bỏ ngỏ.* Bao nhiêu trong mất mát của kì Katian đến sớm hơn. Một nghiên cứu theo những lát mịn thấy một sự suy giảm bắt đầu trong kì Katian, vài triệu năm trước băng [@rasmussen2019].
:::

Bạn đã gặp hiệu ứng này trước đây. Nếu sau một lớp là một khoảng trống trong đá, các lần tìm thấy cuối cùng dồn lại ở mép dưới của khoảng trống. Hoá thạch cũng ít, nên lần tìm thấy cuối cùng của một chi thường nằm dưới chỗ kết thúc thật của nó. Chương 14, Ngày tiểu hành tinh rơi, tính kĩ điều này ([[signor-lipps-effect>|hiệu ứng Signor và Lipps]]).

Có một bài học thứ hai. Con số 9 phần trăm ở trên là tốc độ cho *loài*. Bảng thì đếm *chi*. Một chi chết khi loài cuối cùng của nó chết, nên chi tồn tại lâu hơn loài, và tốc độ bình thường của chúng thấp hơn.

## Điều gì khiến mất mát này khác lạ

Sự mất đi của những cái tên thuộc hàng lớn nhất đã biết. Thế mà các vùng biển kỉ Silur vận hành gần như trước: tay cuộn trên bùn, san hô và bọt biển bằng đá trên rạn, huệ biển phía trên chúng. Một bài tổng quan gọi đó là một mất mát rất lớn về số loại và một mất mát nhẹ về cách sống [@harper2024]. Cuối kỉ Permi thì khác, như Chương 12, Mất mát lớn nhất, sẽ kể. Vậy câu "lớn đến đâu?" có hai phần: bao nhiêu loại, và những cách sống nào.

::: check chk:e4-08-two-stages
Kì A mất 30 phần trăm số chi trong 10 triệu năm, và kì B mất 12 phần trăm trong 2 triệu năm. Kì nào có tốc độ cao hơn? Kì nào mất nhiều chi hơn, nếu cả hai bắt đầu với 1 000 chi?
:::

::: check chk:e4-08-why-drop-singletons
Vì sao những chi chỉ được biết từ một kì lại làm hỏng phép so sánh giữa một kì dài 11 triệu năm và một kì dài 2 triệu năm?
:::
