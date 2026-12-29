---
title: Một bệnh nhân và một dòng con cháu
source: content/F11-bioethics-and-biosafety/06-editing-people/01-one-patient-and-a-line-of-heirs.md
source_hash: "32916cc7"
translator: agent:f11-ch06
reviewed_by: ""
---

Ngày 16 tháng 11 năm 2023, cơ quan quản lí thuốc ở London đăng một trang tin. Nhan đề nói về một "liệu pháp gene đầu tiên trên thế giới nhằm chữa khỏi bệnh hồng cầu hình liềm" [@mhra2023]. Trang tin để lại cho người đọc một câu hỏi. Điều gì xảy ra với con của một người đã được điều trị?

Bạn đã biết căn bệnh này từ Tập G1. Một người mắc bệnh khi cả hai bản sao của một gene bị biến đổi. Đó là gene của haemoglobin, protein màu đỏ của máu. Bệnh là tính trạng [[autosomal-recessive>|lặn trên nhiễm sắc thể thường]]: có một bản sao biến đổi thì bạn là thể mang, có hai thì bạn mắc bệnh. Hồng cầu trở nên cứng và làm tắc các mạch nhỏ, và điều đó gây đau.

Trong liệu pháp này, bác sĩ thu [[stem-cell>|tế bào gốc]] của máu. Trong phòng thí nghiệm, một công cụ [[gene-editing>|chỉnh sửa gene]] làm một thay đổi trong DNA của chúng. Các tế bào trở về, định cư trong tuỷ xương và tạo ra máu có haemoglobin hoạt động được. Tập G21 kể phần sinh học. Với chương này, một dữ kiện là đủ: chỉ tế bào của máu bị thay đổi.

## Hai loại tế bào

Gần như mọi tế bào của cơ thể bạn chấm dứt cùng với bạn: da, cơ, máu, não. Một nhóm nhỏ trong buồng trứng hoặc tinh hoàn tạo ra trứng hoặc tinh trùng. Chỉ DNA của chúng mới đến được với một đứa con.

::: definition def:somatic-editing (Chỉnh sửa gene soma) {lean="none: a term in words and not a mathematical statement"}
**Chỉnh sửa gene soma** là chỉnh sửa gene trong những tế bào của cơ thể không tạo ra trứng hay tinh trùng. Thay đổi ở lại với người đã được điều trị.
:::

::: definition def:germline-editing (Chỉnh sửa gene dòng mầm) {lean="none: a term in words and not a mathematical statement"}
**Chỉnh sửa gene dòng mầm** là chỉnh sửa gene trong một trứng, trong một tinh trùng, trong những tế bào tạo ra chúng, hoặc trong một phôi sớm. Thay đổi có thể đi sang con của người đó và các thế hệ sau. Các báo cáo gọi nó là *chỉnh sửa gene di truyền được* khi người ta dự định cho mang thai.
:::

Một phôi sớm nằm trong ô thứ hai vì mọi tế bào của cơ thể sau này đều từ nó mà ra, kể cả trứng hoặc tinh trùng.

## Hai gia đình

Hãy đọc @fig:f11-06-body-or-heirs từ trên xuống dưới. Hình vuông là nam, hình tròn là nữ. Hình thoi là một người mà giới tính không quan trọng với câu chuyện. Dấu chấm là cách chúng tôi đánh dấu thay đổi.

::: figure fig:f11-06-body-or-heirs {fig=f11-06-body-or-heirs width=1 alt="Hai cây phả hệ, mỗi cây ba thế hệ. Bên trái, thay đổi dừng lại ở đây: một phụ nữ có dấu chấm và một người đàn ông không có; hai con và bốn cháu của họ không có dấu chấm. Bên phải, thay đổi đi tiếp: một phụ nữ có dấu chấm, được chỉnh sửa ở cả hai bản sao từ khi là phôi, và một người đàn ông không có; cả hai con có dấu chấm, và hai trong bốn cháu cũng có."}
Bên trái, một phụ nữ được điều trị khi đã trưởng thành. Bên phải, thay đổi được làm trong một phôi, ở cả hai bản sao của gene. Khi ấy mỗi người con có một bản sao đã thay đổi, và mỗi người cháu nhận nó với xác suất một nửa.
:::

Bên trái, DNA trong trứng của người phụ nữ vẫn như trước. Mỗi người con vẫn nhận từ chị một bản sao gây bệnh. Nếu người cha cũng là thể mang, một đứa con có thể mắc bệnh. Đây là câu trả lời cho dự đoán thứ nhất của bạn: liệu pháp giúp người bệnh, không giúp dòng con cháu.

Bên phải, có ai đó đã làm thay đổi trước khi hỏi được người phụ nữ. Các con của chị có nó, và các cháu của chị có thể có nó.

::: example ex:f11-06-heirs (Bao nhiêu con cháu mang một bản sao đã thay đổi?)
Một người mang thay đổi ở một trong hai bản sao. Mỗi người con nhận nó với xác suất $s = 0.5$. Giả sử mỗi người trong dòng họ có $k = 3$ con, và không người bạn đời nào mang thay đổi đó. Sau $n = 3$ thế hệ, số chắt là
$$ N = k^n = \qty{27}{}. $$
Số chắt mà ta kì vọng là mang thay đổi là
$$ C = (k s)^n = \qty{3.4}{}. $$
Nếu mỗi người có hai con, con số kì vọng giữ nguyên là một ở mỗi thế hệ: thay đổi không lan rộng mà cũng không mất đi.
:::

Vậy câu "nó thay đổi cả nhân loại" nói quá nhiều, và câu "chỉ là một đứa trẻ" nói quá ít. Số người mang có thể vẫn nhỏ, nhưng không ai gọi thay đổi ấy về được.

## Chỗ ranh giới không rõ nét

Một loại thuốc cho một cơ quan có thể đến cả những tế bào khác. Năm 2025, một nhóm ở Philadelphia điều trị cho một em bé bằng một loại thuốc chỉnh sửa gene ở gan. Họ viết thẳng rằng ở một em bé đang sống, họ không thể tìm ra liệu có tế bào dòng mầm nào bị thay đổi hay không [@musunuru2025].

Và có những thay đổi đi sang con cháu mà không cần chỉnh sửa gì. Vương quốc Anh cho phép một cách điều trị trong đó phôi nhận ti thể từ trứng của một người hiến [@zou2025]. Ti thể là những phần nhỏ của tế bào có một ít DNA riêng. Một bé gái sinh ra nhờ cách này sẽ truyền chúng tiếp. Vậy câu "nó đi sang con cháu" không thể là toàn bộ lí do để coi chỉnh sửa gene dòng mầm là một trường hợp riêng.

::: check chk:f11-06-which-room
Một người đàn ông được điều trị một bệnh về máu bằng tế bào gốc đã chỉnh sửa. Một năm sau, anh và bạn đời sắp có con. Bạn bè nói: "Tốt quá, bây giờ đứa bé cũng an toàn rồi." Câu này sai ở đâu?
:::

::: check chk:f11-06-three-halves
Một người mang một thay đổi ở một bản sao và có hai con. Xác suất để không người con nào nhận nó là bao nhiêu?
:::
