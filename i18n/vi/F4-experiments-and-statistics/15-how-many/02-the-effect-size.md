---
title: Cỡ hiệu ứng
source: content/F4-experiments-and-statistics/15-how-many/02-the-effect-size.md
source_hash: b8d8e1b8
translator: agent:f4-ch15
reviewed_by: ""
---

Mục trước nói rằng lực luôn là lực đối với một hiệu ứng có cỡ nêu ra. Vậy trước khi tính được lực, bạn phải nói hiệu ứng bạn đang săn lớn thế nào. Một khác biệt thô tự nó không đủ. Một thức ăn nâng khối lượng cá trung bình lên \qty{2}{g} thì dễ bắt nếu cá của một nhóm tản chừng nửa gam, và khó bắt nếu chúng tản mười gam, vì độ tản là nhiễu mà khác biệt phải nổi lên trên. Cỡ quan trọng đối với lực là khác biệt đo so với độ trải.

Hình dung hai cặp nhóm. Trong cặp thứ nhất hai trung bình cách nhau \qty{2}{g} và cá trong một nhóm tản chừng \qty{1}{g}; khoảng cách gấp đôi độ trải, và nó nổi lên ngay từ cái nhìn đầu tiên. Trong cặp thứ hai cùng khoảng cách \qty{2}{g} nằm giữa những con cá tản chừng \qty{8}{g}; bây giờ khoảng cách chỉ bằng một phần tư độ trải và lạc trong nhiễu. Khoảng cách thô là như nhau \qty{2}{g} ở cả hai. Cái đổi là khoảng cách theo đơn vị độ trải, và đó là đại lượng mà lực phụ thuộc vào.

::: definition def:f4-15-effect-size (Cỡ hiệu ứng)
**Cỡ hiệu ứng** của một so sánh là khác biệt thật giữa các trung bình nhóm biểu diễn theo đơn vị độ trải của các phép đo,
$$ \delta = \frac{\text{khác biệt giữa các trung bình nhóm}}{\text{độ lệch chuẩn của các phép đo}}. $$
Nó là một số thuần không đơn vị, vì đơn vị của khác biệt triệt tiêu đơn vị của độ trải. Một $\delta$ bằng 1 nghĩa là hai trung bình cách nhau một độ lệch chuẩn; một $\delta$ bằng 0,2 nghĩa là chúng cách nhau một phần năm độ lệch chuẩn, chôn vùi trong độ trải. Độ lệch chuẩn ở đây là cái trong một nhóm, không phải độ trải của tất cả các phép đo gộp thành một tập, vì khoảng cách giữa các nhóm sẽ nới rộng cái đó.
:::

Vì cỡ hiệu ứng không mang đơn vị, nó cho bạn so sánh tầm với của các nghiên cứu đo những thứ khác nhau. Một nghiên cứu về khối lượng cá tính bằng gam và một nghiên cứu về chiều dài rễ tính bằng milimét đều có thể báo cáo một $\delta$ bằng 0,5, và con số chung đó nói hai hiệu ứng khó phát hiện như nhau so với nhiễu riêng của chúng. Đó là cùng mánh đã làm cho thống kê F của Chương 13 là một tỉ số thuần và thống kê t của Chương 11 là một tín hiệu trên nhiễu: chia cho một thước đo của độ trải biến một khác biệt theo đơn vị thô thành một khác biệt bạn có thể phán xét.

::: example ex:f4-15-work-out-d (Cỡ hiệu ứng của thức ăn cá)
Cá đối chứng có khối lượng trung bình \qty{40}{g} và thức ăn được kì vọng nâng trung bình lên \qty{42}{g}, một khác biệt \qty{2}{g}. Cá của một nhóm tản với độ lệch chuẩn \qty{4}{g}. Cỡ hiệu ứng là
$$ \delta = \frac{\qty{2}{g}}{\qty{4}{g}} = 0.5, $$
nên thức ăn dịch trung bình đi nửa độ lệch chuẩn. Đó là một hiệu ứng tầm trung: đủ lớn để có ý nghĩa với một trại cá, đủ nhỏ để một nghiên cứu cẩu thả bỏ sót.
:::

Bạn nên đặt ra phát hiện một hiệu ứng lớn thế nào? Câu trả lời trung thực đến từ sinh học, không từ một bảng. Bạn chọn khác biệt nhỏ nhất đủ để đổi điều bạn làm: cái nâng năng suất nhỏ nhất đáng với giá thức ăn, cái hạ huyết áp nhỏ nhất đáng với một tác dụng phụ. Khác biệt đáng giá nhỏ nhất đó, chia cho độ trải bạn kì vọng, là cỡ hiệu ứng để lên kế hoạch. Như một hướng dẫn thô, nhiều lĩnh vực gọi một $\delta$ gần 0,2 là nhỏ, gần 0,5 là trung bình và gần 0,8 là lớn [@cohen1988], nhưng đây là quy ước chứ không phải luật, và một hiệu ứng nhỏ có thể quan trọng hơn một hiệu ứng lớn khi mức đặt cược cao.

::: check chk:f4-15-standardise
Một loại thuốc hạ nhịp tim nghỉ trung bình đi 4 nhịp một phút, và nhịp tim nghỉ trong nhóm tản với độ lệch chuẩn 8 nhịp một phút. Tính cỡ hiệu ứng. Nó nhỏ, trung bình hay lớn theo hướng dẫn thô ở trên?
:::

Bây giờ bạn đã có hai thứ mà lực cần: một mục tiêu, cỡ hiệu ứng, và chính khái niệm lực. Mục kế tiếp thêm mức và cỡ mẫu và cho thấy bốn đại lượng khóa với nhau, sao cho cố định ba cái thì cái thứ tư đã định.
