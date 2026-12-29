---
title: Giá của ATP trong ba tế bào
source: content/M2-metabolism/02-atp-pays-for-work/04-the-price-in-three-cells.md
source_hash: "ee400534"
translator: agent:m2-ch02
reviewed_by: ""
---

Một thanh niên nằm ngửa, một bắp chân đặt trong vòng của một nam châm lớn. Anh không cảm thấy gì. Nam châm lắng nghe phosphorus trong cơ của anh. Hạt nhân phosphorus đáp lại sóng vô tuyến bằng một âm riêng, cao hơn hay thấp hơn một chút tuỳ theo phân tử chứa nó. Sau vài phút, một đường cong hiện ra. Nó có một ngọn đồi cho phosphate tự do, ba ngọn cho ATP, và một ngọn cao cho một chất mà bạn sẽ gặp ở mục sau. Đó là phép [[nuclear-magnetic-resonance|cộng hưởng từ hạt nhân]], và nó cân các phân tử trong cơ sống mà không cần một vết cắt.

Thiếu một ngọn đồi. ADP tự do quá ít nên không thấy được.

## Bị giữ hay tự do?

Điều đó thật lạ. Khi một phòng thí nghiệm làm đông một mẩu cơ, nghiền nó ra rồi đo toàn bộ ADP trong đó, thì ADP có mặt. Trong cơ chuột cống, nó bằng khoảng một phần chín lượng ATP (BNID 100861 và 100862) [@milo2010]. Nó trốn ở đâu?

Nó ngồi trên các protein. Những sợi mảnh của cơ làm bằng actin, và mỗi mẩu actin giữ một ADP. Actin giữ chặt, và một ADP bị giữ thì không tham gia vào $Q$. Định luật ở @eq:m2-02-price đếm những phân tử được tự do phản ứng. Vậy ta cần ADP tự do, mà không ai thấy nó. Làm sao đo được cái bạn không nhìn thấy?

::: evidence ev:m2-02-free-adp (Bao nhiêu ADP là tự do?)
*Câu hỏi.* ADP mà bạn tìm thấy trong một mô đã nghiền có phải cũng là ADP mà các enzyme của tế bào sống gặp không?

*Phương pháp.* Richard Veech và các đồng nghiệp, trong đó có Hans Krebs, dùng hai phản ứng enzyme nhanh tới mức chúng phải ở gần cân bằng trong tế bào. Cả hai đều có ATP và ADP trong số các chất tham gia. Nhóm đo mọi chất còn lại trong cơ chuột cống, não chuột cống và máu người đã làm đông, và lấy các hằng số cân bằng từ ống nghiệm. Nếu một phản ứng nằm yên, ta tính được ẩn số duy nhất [@veech1979].

*Đối chứng.* Hồng cầu. Nó có ít chỗ giữ ADP. Ở đó các lượng đo được phải khớp với ống nghiệm, và chúng khớp thật. Tính theo đơn vị mười triệu lít trên mol, hằng số của phản ứng thứ nhất là 0,699 trong tế bào và 0,725 trong ống nghiệm.

*Kết quả.* Trong não và trong cơ, các con số lệch từ 20 lần trở lên khi đưa toàn bộ ADP vào. Với lượng ADP tự do tính từ phản ứng này, phản ứng kia cũng khớp.

*Loại trừ.* Ý nghĩ rằng toàn bộ ADP của các mô này là tự do. Hai enzyme với những bạn phản ứng khác nhau khó mà cùng sai với một thừa số như nhau.

*Còn bỏ ngỏ.* Câu trả lời dựa vào việc hai phản ứng ở gần trạng thái nằm yên, và nó là một trung bình trên cả tế bào.
:::

Vậy một bảng đếm toàn bộ ADP làm tiền công trông quá nhỏ, và với cơ thì lệch vài kilôjun. Hồng cầu thì an toàn. Cơ cần cả nam châm lẫn enzyme: đo cái gì thấy được, và tính ra ADP.

## Ba tế bào đặt cạnh nhau

Giờ ta có thể đặt ba tế bào cạnh nhau. Tất cả được tính ở \qty{37}{°C} từ giá trị chuẩn \qty{-30.5}{kJ/mol}.

| Tế bào | ATP, mmol/L | ADP tự do, mmol/L | phosphate, mmol/L | $\Delta G$ trong tế bào, kJ/mol |
| --- | --- | --- | --- | --- |
| Hồng cầu người | 2,25 | 0,25 | 1,65 | −52,7 |
| Cơ bắp chân người khi nghỉ | 8,2 | 0,016 | 3,96 | −60,9 |
| *Escherichia coli*, lớn lên bằng glucose | 9,6 | 0,56 | 20 | −47,9 |

Jerzy Zoladz và các đồng nghiệp đo mười lăm nam thanh niên, phần lớn ngoài hai mươi tuổi một chút. Lượng ATP là một giá trị quen dùng mà nhóm lấy lại chứ không đo [@zoladz2010]. Vi khuẩn là một chủng vô hại của phòng thí nghiệm. Bryson Bennett và các đồng nghiệp đo ATP và ADP của nó, còn phosphate thì *giả định* [@bennett2009]. ADP ở đây là toàn bộ ADP, bị giữ hay tự do, nên tiền công thật có thể lớn hơn.

@fig:m2-02-three-cells vẽ cũng những số ấy thành cột. Giá trị chuẩn là một con số cho cả ba. Giá trị trong tế bào thì mỗi nơi một khác, và luôn lớn hơn, từ 17 tới 30 kilôjun.

::: figure fig:m2-02-three-cells {fig=m2-02-three-cells width=1 alt="Một biểu đồ cột của năng lượng tự do, các cột đi xuống dưới vạch không. Mỗi tế bào trong ba tế bào có hai cột. Cột nhạt là giá trị chuẩn, 30,5 kilôjun trên mol dưới vạch không, ba lần như nhau. Cột đậm là giá trị trong tế bào: 52,7 cho hồng cầu người, 60,9 cho cơ bắp chân khi nghỉ, 47,9 cho vi khuẩn. Một dấu ngoặc trên mỗi cột đậm chỉ phần thêm đến từ hỗn hợp."}
Một phản ứng, một giá trị chuẩn, ba tế bào. Các cột nhạt là giá trị chuẩn ở pH 7. Các cột đậm là biến thiên năng lượng tự do trong tế bào, tính từ các nồng độ trong bảng [@milo2010; @zoladz2010; @bennett2009]. Phần nằm dưới đường đứt nét đến từ khoảng cách tới cân bằng.
:::

::: pitfall
Các tác giả của nghiên cứu về cơ in con số \qty{-63.9}{kJ/mol} cho bắp chân khi nghỉ, hơn bảng của ta 3 kilôjun. Nhóm bắt đầu từ một giá trị chuẩn khác, chọn cho lượng magnesium và độ acid trong cơ.
:::

## Khi tiền công giảm xuống

Sau khi làm việc nặng, bức tranh khác đi. Cũng những người ấy vận động bắp chân cho tới khi nó không làm tiếp được nữa. Khi đó ADP tự do trong cơ cao gấp năm tới sáu lần, và phosphate tăng hơn bốn lần. Theo phép tính của các tác giả, tiền công đã giảm từ \qty{-63.9}{kJ/mol} xuống \qty{-54.7}{kJ/mol} [@zoladz2010]. Trong phép tính này, ATP trước và sau như nhau.

Cái bơm đẩy sodium ra khỏi tế bào phải được trả gần đủ cả giá cho mỗi vòng. Trong tim chuột cống, nó cần khoảng \qty{50}{kJ/mol} (BNID 103967) [@milo2010]. Nếu tiền công xuống dưới giá của công, cỗ máy đứng yên, ngay cả trong một tế bào đầy ATP. Vậy đừng hỏi một tế bào mệt mỏi rằng nó có bao nhiêu ATP. Hãy hỏi $Q$ cách $K$ bao xa.

::: check chk:m2-02-liver-count
Một tế bào gan chuột cống có, tính tất cả, \qty{3.38}{mmol/L} ATP, \qty{1.32}{mmol/L} ADP và \qty{4.8}{mmol/L} phosphate (BNID 100858, 100859 và 100865). Hãy tính $Q$ và $\Delta G$ ở \qty{37}{°C}. Giá trị thật lớn hơn hay nhỏ hơn, và vì sao?
:::

::: check chk:m2-02-why-red-cell
Vì sao hồng cầu là một đối chứng tốt trong công trình của Veech và các đồng nghiệp?
:::
