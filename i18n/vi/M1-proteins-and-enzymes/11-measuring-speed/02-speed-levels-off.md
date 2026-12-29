---
title: Tốc độ đi ngang
source: content/M1-proteins-and-enzymes/11-measuring-speed/02-speed-levels-off.md
source_hash: "2b620cf6"
translator: agent:m1-ch11
reviewed_by: ""
---

Bây giờ hãy xếp tám bình thành một hàng. Mỗi bình có cùng lượng invertase, cùng dung dịch đệm và một lượng đường khác nhau. Đo tốc độ ban đầu trong từng bình. Đây là thí nghiệm thứ hai của bài báo [@michaelis1913].

| Sucrose, mmol/L | 7,7 | 15,4 | 30,8 | 48 | 96 | 192 | 385 | 770 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Tốc độ ban đầu, độ mỗi phút | 0,0267 | 0,0350 | 0,0500 | 0,0583 | 0,0682 | 0,0750 | 0,0750 | 0,0630 |

Hãy đọc từ bên trái. Từ 7,7 đến \qty{30.8}{mmol/L}, đường tăng bốn lần, còn tốc độ tăng chưa tới hai lần. Từ 96 đến 385, đường lại tăng bốn lần, và tốc độ chỉ thêm một phần mười. Ở tận cùng bên phải nó còn giảm. Mục 7 sẽ trở lại với bình cuối ấy.

Trong Tập F2 bạn đã gặp các phản ứng bậc một: chất phản ứng gấp đôi, tốc độ gấp đôi. Phản ứng này bắt đầu gần như thế và kết thúc gần như ở bậc không, nơi thêm chất phản ứng không thay đổi gì. Không một bậc nào mô tả được nó.

## Cái gì đã đầy?

Có một thứ trong bình chạm tới giới hạn. Đó không phải là đường, và không phải là nước. Hãy thử với enzyme. Trong thí nghiệm thứ tư, Michaelis và Menten dùng một nửa lượng của cùng dung dịch enzyme.

::: example ex:m1-11-half-the-enzyme (Một nửa enzyme)
Hãy so sánh ba bình chỉ khác nhau ở enzyme.

| Sucrose, mmol/L | Đủ lượng | Nửa lượng | Tỉ số |
| --- | --- | --- | --- |
| 48 | 0,0583 | 0,0284 | 2,05 |
| 192 | 0,0750 | 0,0374 | 2,01 |
| 385 | 0,0750 | 0,0365 | 2,05 |

Các tốc độ tính bằng độ mỗi phút. Ở \qty{385}{mmol/L}, thêm đường không đem lại gì. Ở đó enzyme gấp đôi vẫn đem lại tốc độ gấp đôi, như ở mọi chỗ khác trong bảng. Vậy chính enzyme đặt ra giới hạn.
:::

Thế là xong dự đoán thứ nhất. Tăng enzyme gấp đôi làm tốc độ ban đầu gấp đôi ở mọi lượng đường. Tăng đường gấp đôi chỉ làm được thế khi có ít đường.

## Những enzyme bận rộn

Lời giải thích mà Michaelis và Menten dùng đến từ Victor Henri ở Paris, mười năm trước đó. Muốn bị cắt, một sucrose trước hết phải ngồi vào enzyme. Hai bên tạo thành một *phức chất* lỏng lẻo. Phức chất tồn tại trong chốc lát. Rồi nó rời ra, hoặc thành cái như trước đó, hoặc thành enzyme và sản phẩm. Viết E cho enzyme tự do, S cho cơ chất, ES cho phức chất và P cho sản phẩm:

$$ \mathrm{E} + \mathrm{S} \rightleftharpoons \mathrm{ES} \longrightarrow \mathrm{E} + \mathrm{P}. $$

Một enzyme đang giữ một cơ chất thì không nhận được cơ chất khác. Nó *bận*. Tốc độ sản phẩm xuất hiện bằng số enzyme đang bận nhân với số lần mỗi enzyme làm xong trong một đơn vị thời gian. Và điều đó giải thích đường cong (@fig:m1-11-busy-enzymes):

- *Ít cơ chất.* Phần lớn enzyme còn tự do và chờ. Tăng cơ chất gấp đôi thì số enzyme bận cũng gần gấp đôi. Tốc độ gần như gấp đôi.
- *Nhiều cơ chất.* Một enzyme vừa thả sản phẩm ra thì cơ chất tiếp theo đã ở đó. Gần như mọi enzyme đều bận suốt. Thêm cơ chất cũng không tìm được enzyme nào rảnh. Nhưng trong bình không có hàng người xếp chờ. Một cơ chất trôi dạt và va vào mọi thứ, cả enzyme đang bận lẫn thành bình.

::: figure fig:m1-11-busy-enzymes {fig=m1-11-busy-enzymes width=1 alt="Một đường cong của tốc độ theo nồng độ cơ chất, lên dốc rồi đi ngang bên dưới một đường đứt nét ghi tốc độ cực đại. Ba cửa sổ nhỏ, mỗi cửa sổ có mười enzyme màu mận với một khía cho cơ chất. Trong cửa sổ thứ nhất, hai trên mười khía giữ một cơ chất màu lam, trong cửa sổ thứ hai là năm, trong cửa sổ thứ ba là chín."}
Vì sao tốc độ đi ngang. Mỗi cửa sổ cho thấy mười enzyme ở một điểm của đường cong. Tốc độ đi theo số enzyme đang bận. Đường cong được tính ra, còn các enzyme là hình vẽ và không đúng tỉ lệ.
:::

## Hãy làm một enzyme

Bạn có thể cảm thấy cả hai đầu của đường cong bằng chính bàn tay mình. Trò chơi này bắt nguồn từ một thí nghiệm của nhà sinh thái học C. S. Holling, trong đó người ta nhặt những cái đĩa nhỏ. Mục 8 kể nó liên quan gì tới những con vật đi săn.

::: lab lab:m1-11-hand (Bàn tay bạn là một enzyme) {kind=activity kit=kitchen hazard=0 minutes=40 people=self replicates=3 control="cùng số đĩa ấy, nhặt khi mở mắt, để bỏ phần tìm kiếm và giữ lại phần cầm nắm"}
*Câu hỏi.* Số đĩa mà một bàn tay nhặt được trong 30 giây phụ thuộc thế nào vào số đĩa nằm trên bàn?

*Dự đoán của bạn.* Hãy vẽ đường cong trước khi bắt đầu. 80 đĩa có cho gấp đôi 40 đĩa không?

::: safety
Dùng đĩa giấy hoặc miếng mì khô rộng hơn 2 xentimét, và để xa trẻ nhỏ, vì các em có thể bị hóc. Dọn cốc và vật sắc khỏi bàn, vì một người trong hai bạn làm việc với mắt nhắm. Sau đó không ăn thứ gì trên bàn. Giấy bỏ vào thùng giấy.
:::

*Bạn cần.* Hai người, 80 đĩa giấy khoảng 3 xentimét, một cái hộp, một đồng hồ, và một hình vuông 60 nhân 60 xentimét đánh dấu trên bàn.

*Các bước.*

1. Rải 5 đĩa lên hình vuông. "Enzyme" nhắm mắt và dùng một tay.
2. Trong 30 giây, enzyme gõ một ngón tay lên hình vuông. Khi ngón tay chạm một đĩa, bàn tay nhặt nó lên, bỏ vào hộp bên cạnh hình vuông, rồi quay lại.
3. Cứ mỗi đĩa được nhặt đi, người kia đặt một đĩa mới lên hình vuông, ở một chỗ khác. Nhờ vậy số đĩa trên bàn giữ nguyên, và lúc nào bạn cũng đo tốc độ ban đầu.
4. Đếm số đĩa trong hộp. Làm như thế ba lần.
5. Làm lại với 10, 20, 40 và 80 đĩa, theo một thứ tự xáo trộn.
6. *Đối chứng.* Làm 5 và 80 thêm một lần nữa với mắt mở.

*Bảng của bạn.* Mỗi lần thử một dòng: số đĩa trên bàn, số đĩa trong hộp, mắt mở hay nhắm. Vẽ trung bình của mỗi nhóm ba lần theo số đĩa trên bàn.

*Từ bảng tới câu trả lời.* Ở đầu bên trái, việc tìm kiếm quyết định nhịp. Ở đầu bên phải là việc cầm nắm: kẹp, nhấc, thả. Khi mở mắt hầu như không phải tìm, nên hai con số của đối chứng phải nằm gần nhau. Nếu không, có một thứ khác đang thay đổi.

*Điều gì có thể sai.* Bạn nhớ dần chỗ các đĩa nằm, và luyện tập làm bạn nhanh hơn. Thứ tự xáo trộn rải điều này ra mọi điểm. Một bàn tay mỏi thì ngược lại.
:::

::: check chk:m1-11-order
Tốc độ của một phản ứng enzyme hầu như không đổi khi bạn tăng cơ chất gấp đôi. Ở đó phản ứng có bậc mấy theo cơ chất? Điều đó nói gì về enzyme?
:::
