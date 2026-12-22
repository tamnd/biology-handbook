---
title: Đóng gói và phóng thích
source: content/C1-cell-biology/08-the-export-route/04-packing-and-release.md
source_hash: ad76984b
translator: agent:vi-2027-01
reviewed_by: ""
---

Ở phía trans của bộ máy Golgi, insulin đã gần tới nhà, nhưng nó chưa phải là insulin. Nó vẫn là proinsulin, và giờ nó phải được đóng gói, cắt và dự trữ cho tới khi cơ thể cần tới. Một tế bào beta không rỉ insulin ra suốt thời gian. Nó giữ một kho lớn và buông ra một đợt dồn khi đường huyết tăng. Phần này theo chặng cuối của con đường: việc đóng vào các hạt, nhát cắt cuối cùng, và sự phóng thích.

## Vào một hạt

Ở phía trans, proinsulin được đóng vào một **secretory granule** (hạt tiết), một túi màng lớn hơn và đặc hơn những túi vận chuyển nhỏ của hành trình. Bên trong hạt, hai enzyme cắt proinsulin: chúng lấy đi phần C và để lại insulin hoàn chỉnh, phần A và phần B được giữ bởi các liên kết disulfide của chúng. Phần C tự do, gọi là C-peptide, ở lại trong hạt và được phóng thích cùng insulin, nên một bác sĩ có thể đo nó để biết các tế bào của chính một người đã tạo ra bao nhiêu insulin.

Bên trong hạt, insulin không ở trạng thái rời. Với sự giúp đỡ của zinc và calcium, các phân tử insulin đóng lại với nhau thành những tinh thể chặt và đều. Đây là lí do một hạt có một lõi sẫm màu, đặc dưới kính hiển vi điện tử. Đóng gói hormone ở dạng rắn cho phép tế bào dự trữ rất nhiều hormone trong một không gian nhỏ, sẵn sàng cho một đợt phóng thích nhanh.

::: evidence ev:granule (Một hạt lớn cỡ nào, và nó chứa bao nhiêu insulin?)
*Câu hỏi.* Một hạt dự trữ insulin rộng bao nhiêu, và một hạt chứa bao nhiêu phân tử insulin?

*Phương pháp.* Các nhà nghiên cứu đông lạnh tế bào beta của một dòng tế bào chuột nhắt và xem từng hạt bằng hai loại kính hiển vi điện tử. Một loại cho chiều rộng của cả hạt. Loại kia cho một hình ảnh sắc nét về tinh thể ở lõi, nhờ đó có thể đọc được khoảng cách giữa các phân tử insulin trong tinh thể và tính ra số phân tử trong lõi.

*Đối chứng.* Khoảng cách trong lõi khớp với tinh thể zinc-insulin đã biết, nên lõi đặc là một tinh thể của hormone chứ không phải một loại vật chất đặc nào khác.

*Kết quả.* Cả một hạt rộng khoảng \qty{250}{nm}, và lõi đặc rộng khoảng \qty{200}{nm} [@asai2022]. Từ kích thước của lõi và khoảng cách của tinh thể, một hạt chứa khoảng 60,000 phân tử insulin. Một ước lượng cũ hơn, từ những năm 1980, cho khoảng 200,000 đối với một hạt ở người, nên con số chính xác vẫn còn bỏ ngỏ; nhưng bậc độ lớn, hàng chục tới hàng trăm ngàn, thì rõ.

*Loại trừ.* Nó loại trừ ý nghĩ rằng insulin được dự trữ ở trạng thái rời trong hạt. Lõi là một tinh thể đặc và đều.

*Còn bỏ ngỏ.* Số đếm đến từ một dòng tế bào chuột nhắt, và nó dựa trên một mô hình của tinh thể. Một hạt tế bào beta người có thể chứa một số khác, và các ước lượng cũ và mới chưa khớp nhau.
:::

::: example ex:how-many-grains (Số hạt cho một bữa ăn)
Một tế bào beta giữ khoảng 10,000 hạt trong kho. Giả sử nó trút ra khoảng \qty{1e7}{} phân tử insulin sau một bữa ăn, một con số tròn. Nếu một hạt chứa khoảng 60,000 phân tử [@asai2022], thì số hạt mà tế bào trút ra là
$$ N = \frac{\qty{1e7}{}}{60000} \approx \qty{170}{}. $$
Vậy một tế bào chỉ trút ra khoảng một trăm hạt cho một bữa ăn, một phần nhỏ của kho. Một tế bào beta giữ kho sẵn sàng, đó là lí do nó có thể đáp ngay và không phải tạo insulin mới mỗi lần. Kho, được dựng chậm qua nhiều giờ, được rút ra mỗi lần một ít.
:::

## Buông ra: xuất bào

Một hạt đầy chờ gần màng sinh chất. Khi đường huyết tăng, tế bào beta thu đường vào, đốt nó, và các tín hiệu từ sự đốt đó khiến các hạt di chuyển tới màng và hoà vào nó. Màng hạt nối với màng sinh chất, và thứ chứa bên trong, insulin và C-peptide, đổ ra máu bên ngoài. Việc phóng thích thứ chứa trong một hạt theo cách này, bằng sự hoà màng của nó với màng sinh chất, là **xuất bào**.

Bước hoà màng cuối cùng được điều hành bởi các protein kéo hai màng lại với nhau, các [[snare-protein>|protein SNARE]], được một [[rab-gtpase>|Rab GTPase]] dẫn tới đúng chỗ. Bạn gặp cả hai trong Tập C6, nơi bộ máy giao thông túi là chủ đề. Ở đây điểm chính là khuôn mẫu: hạt chờ, và chỉ một tín hiệu mới buông nó.

::: mechanism mech:insulin-journey (Insulin từ ribosome tới máu)
1. Một ribosome tạo ra proinsulin thẳng vào lưới nội chất, được đoạn tín hiệu của nó dẫn đường (@sec:a-protein-made-for-export).
2. Proinsulin gấp và tạo ba liên kết disulfide của nó, và khâu kiểm tra chất lượng giữ nó lại cho tới khi nó gấp xong (@sec:folding-and-the-quality-check).
3. Một túi COPII mang proinsulin từ lưới nội chất tới phía cis của bộ máy Golgi (@sec:the-journey-and-the-clock).
4. Proinsulin đi qua chồng túi Golgi và được đóng, ở phía trans, vào một hạt tiết.
5. Bên trong hạt, các enzyme cắt proinsulin thành insulin và C-peptide, và insulin đóng thành một tinh thể đặc với zinc.
6. Khi đường huyết tăng, hạt hoà vào màng sinh chất, và insulin cùng C-peptide đổ ra máu.

::: figure fig:c1-08-insulin-journey {fig=c1-08-insulin-journey width=1 alt="Một dải sáu khung dọc theo một tế bào, từ nhân tới một mạch máu. Một: một ribosome luồn một chuỗi vào lưới nội chất. Hai: chuỗi gấp lại với ba cầu nối. Ba: một túi nhỏ mang nó tới một chồng túi. Bốn: nó rời chồng túi được đóng trong một hạt lớn hơn. Năm: bên trong hạt, chuỗi bị cắt và các mảnh đóng thành một lõi sẫm. Sáu: hạt hoà vào màng sinh chất và trút ra mạch máu."}
Cả con đường trong sáu bước. Số của mỗi khung là số của bước. Hãy theo một chấm hàng hoá từ khung đầu tới khung cuối. Không theo tỉ lệ.
:::
:::

## Hai kiểu tiết

Insulin rời đi từ một kho chờ tín hiệu. Đây là sự tiết có điều hoà: tế bào dựng một kho hạt và chỉ trút ra khi được gọi. Nhưng một tế bào cũng gửi ra một số protein suốt thời gian, không có kho và không chờ, như các protein dựng nên mạng lưới quanh tế bào. Đây là sự tiết liên tục, một dòng đều đi thẳng từ bộ máy Golgi tới màng. Cả hai dùng chung phần đầu của con đường. Chúng tách ra ở phía trans của bộ máy Golgi, nơi hàng hoá có điều hoà được đóng vào các hạt đang chờ còn hàng hoá liên tục được gửi thẳng ra ngoài.

::: compare cmp:two-secretions (Hai cách gửi một protein ra ngoài)
| | Khi nào nó rời đi | Có kho không? | Ví dụ |
| --- | --- | --- | --- |
| Sự tiết có điều hoà | Chỉ khi có tín hiệu, như khi đường huyết tăng | Có, một kho hạt chờ gần màng | Insulin từ một tế bào beta |
| Sự tiết liên tục | Suốt thời gian, nhanh như lúc nó được tạo ra | Không, một dòng đều từ bộ máy Golgi | Các protein của mạng lưới quanh tế bào |
:::

::: check chk:c1-08-store-use
Một tế bào beta giữ một kho lớn hạt insulin gần màng của nó. Tế bào có thể làm gì với một kho như vậy mà một tế bào tạo insulin mới cho mỗi bữa ăn không thể làm?
:::

::: check chk:c1-08-dense-core
Vì sao việc đóng insulin thành một tinh thể đặc, thay vì giữ nó ở trạng thái rời trong hạt, giúp một tế bào phải dự trữ nhiều hormone và phóng thích nhanh?
:::

::: check chk:c1-08-which-secretion
Một protein được tạo ra và gửi ra ngoài với tốc độ đều, không có kho và không chờ tín hiệu. Đây là sự tiết có điều hoà hay sự tiết liên tục? Hãy nêu một loại protein rời tế bào theo cách này.
:::
