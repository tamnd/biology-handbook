---
title: Cây quan hệ qua các thang đo
source: content/E1-evolution/13-trees-of-relationship/08-trees-across-scales.md
source_hash: 565b411a
translator: agent:e1-ch13
reviewed_by: ""
---

Cùng một hình vẽ, một đường tách thành hai, dùng được cho một virus trong một thành phố và cho mọi động vật có xương sống. Cái thay đổi là chiếc đồng hồ.

## Từ vài tuần đến hàng trăm triệu năm

| Cây | Các ngọn | Thời gian từ gốc đến ngọn | Những đặc điểm thay đổi với tốc độ phù hợp |
| --- | --- | --- | --- |
| một đợt dịch trong bệnh viện | mẫu virus của bệnh nhân | vài tuần đến vài năm | những đoạn virus thay đổi nhanh |
| các con sao la | cá thể của một loài | hàng nghìn năm | toàn bộ hệ gene |
| vượn lớn và người | loài | khoảng 10 triệu năm | hàng triệu chữ cái |
| hà mã và cá voi | bộ và họ | hàng chục triệu năm | gene mã hoá protein, các bản sao trong hệ gene |
| thằn lằn và tuatara | những nhóm lớn và cổ | khoảng 250 triệu năm | protein, xương |

Hãy đi dọc cột cuối. Một đặc điểm không bao giờ thay đổi thì không cho phiếu nào. Một đặc điểm thay đổi quá nhanh thì cho phiếu sai, vì cùng một chữ quay lại do ngẫu nhiên. Vậy mỗi cây cần những đặc điểm thay đổi *khoảng một lần* trong thời gian mà nó bao quát. Ở Valencia, một đoạn virus chậm không tách được hai nhóm. Với tuatara thì đoạn nhanh sẽ chỉ là nhiễu.

## Niên đại trên một cây

Phần lớn các cây của chương này cho thấy thứ tự mà không cho số năm. Số năm vào cây bằng cách nào?

Giả sử hai gene tích các chữ mới với cùng một tốc độ đều. Khi đó số chỗ khác nhau cho biết chúng tách nhau bao lâu rồi, như chiều cao của ngọn nến cho biết nó đã cháy bao lâu. Emile Zuckerkandl và Linus Pauling nêu ý tưởng này cho protein vào những năm 1960 [@zuckerkandl1965]. Nó được gọi là [[molecular-clock>|đồng hồ phân tử]]. Đồng hồ phải được chỉnh, và để làm thế bạn cần một nút đã biết tuổi. Hoá thạch cho ta điều đó. Một hoá thạch cho thấy một dòng đã tồn tại vào một thời điểm nhất định, nên nút ở dưới nó *ít nhất* cũng cổ bằng thế.

::: example ex:e1-13-set-the-clock (Chỉnh đồng hồ rồi đọc nó)
Trong một ví dụ bịa ra, gene của hai loài khác nhau ở 40 trên 1000 vị trí. Một hoá thạch xác định tuổi của nút giữa chúng là 20 triệu năm. Vậy cứ mỗi triệu năm có 2 trên 1000 vị trí khác nhau.

Một loài thứ ba khác cả hai loài ở 60 trên 1000 vị trí. Nếu tốc độ như nhau, nút cổ hơn có tuổi $60/2 = 30$ triệu năm.

Nếu dòng thứ ba thay đổi nhanh gấp rưỡi các dòng kia, thì một phần của con số 60 đến từ tốc độ chứ không từ thời gian. Hai dòng kia mỗi dòng tích $1$ vị trí trên 1000 trong một triệu năm, và dòng thứ ba tích $1.5$. Khi đó nút có tuổi $60/(1 + 1.5) = 24$ triệu năm. Cùng những chữ cái ấy cho một niên đại trẻ hơn sáu triệu năm.
:::

Mà các dòng có tốc độ khác nhau thật [@bromham2003]. DNA của cá sấu thay đổi chậm, còn DNA của chim nhanh hơn, dù hai nhóm là chị em của nhau [@green2014]. Vì thế ngày nay các phương pháp cho phép tốc độ thay đổi dọc theo cây và dùng nhiều hoá thạch.

Việc chọn hoá thạch và tốc độ ảnh hưởng đến đâu? Alexandre Hassanin và cộng sự trả lời trong một bảng, cho chính nhóm của chương này [@hassanin2012]. Với ba cách chỉnh đồng hồ và cùng những chữ cái, họ xác định tuổi của nút hà mã và cá voi là 60, 58 và 52 triệu năm. Với gốc của cả nhóm họ được 87, 142 và 59. Ở cách chỉnh thứ hai, độ không chắc chắn của gốc lớn tới 71 triệu năm về mỗi phía.

Vậy *thứ tự* của các nhánh thường được biết rõ hơn nhiều so với *niên đại* của chúng, và những nút trẻ có hoá thạch ở gần được biết rõ hơn những nút cổ không có hoá thạch. Khi đọc một niên đại trên báo, hãy hỏi khoảng sai số và những hoá thạch đã chỉnh đồng hồ.

## Từ cây đến lưới

Ở những thang nhỏ, chính hình vẽ này chạm đến giới hạn. Bên trong một loài, các dòng gặp lại nhau ở mỗi đứa con, vì đứa con nào cũng có cha và mẹ. Đó là một cái lưới chứ không phải một cái cây. Cây của các con sao la là cây của hai *quần thể*. Giữa các loài, con lai có thể mang allele sang, như Chương 12 đã cho thấy. Và vi khuẩn trao gene cho những vi khuẩn không phải là con của chúng (Quyển G1), nên các gene khác nhau của một vi khuẩn có những cây khác nhau. Với động vật lớn trong thời gian dài, cây là một hình vẽ tốt. Với phần còn lại, trước hết hãy hỏi xem các dòng có thể nhập lại hay không.

::: check chk:e1-13-right-speed
Bạn muốn dựng cây của bốn giống lúa mạch đã được trồng tách riêng trong vài thế kỉ. Một đồng nghiệp đưa ra một gene giống hệt nhau ở mọi loài cỏ. Đó có phải là lựa chọn tốt không? Bạn thích loại vị trí nào trong hệ gene hơn?
:::

::: check chk:e1-13-fossil-sets-minimum
Người ta tìm thấy một hoá thạch cá voi có tai kiểu cá voi trong đá 50 triệu năm tuổi. Nó nói gì về tuổi của nút hà mã và cá voi? Nó không nói gì?
:::
