---
title: Chỗ ấy là ở đâu?
source: content/L5-field-biology/04-time-and-place/05-where-was-that.md
source_hash: "8014e802"
translator: agent:l5-ch04
reviewed_by: ""
---

"Cạnh cái cây to gần trường." Có ba cái cây to, và ngôi trường đã dời đi.

Dù vậy lời nói vẫn đi trước. Lời nói vẫn dùng được khi pin đã cạn, và nó bắt được lỗi của một con số. Nhưng phải là lời tốt.

## Nơi chốn bằng lời

Hãy viết từ lớn đến nhỏ, và kết thúc ở một thứ bền lâu: nước, tỉnh, thành phố, con phố hay con sông, rồi một mốc cố định kèm khoảng cách và hướng. Một cây cầu, một ngã tư hay một nhà thờ thì bền. Một chiếc xe đang đỗ, một quầy hàng và cả một cái cây thì không.

"Việt Nam, Hà Nội, hồ Hoàn Kiếm, bờ đông, \qty{40}{m} về phía nam cầu đỏ, trên lối đi." Nếu con số bên cạnh lại chỉ ra giữa biển, người ta biết ngay con số sai.

## Tỉ lệ và hướng bắc

Bản đồ có một *tỉ lệ*. Trên bản đồ 1 trên 10 000, một xentimét là 10 000 xentimét trên mặt đất, tức \qty{100}{m}. Trên bản đồ 1 trên 50 000, nó là \qty{500}{m}. Tỉ lệ cũng định ra bạn chỉ được chính xác đến đâu: một chấm bút chì \qty{1}{mm} che \qty{10}{m} mặt đất trên bản đồ thứ nhất và \qty{50}{m} trên bản đồ thứ hai.

Trên điện thoại, hãy tìm cái thanh nhỏ ở góc màn hình. Phóng to làm bức tranh lớn hơn. Nó không làm hiểu biết của bạn mịn hơn.

Trên hầu hết bản đồ, *hướng bắc* ở phía trên. Kim la bàn chỉ về bắc từ, có thể lệch vài độ so với bắc thật và thay đổi theo năm tháng [@chapman2020]. Hãy ghi bạn đã dùng hướng bắc nào.

## Hai con số cho mỗi điểm

*Vĩ độ* cho biết một điểm ở cách xích đạo bao xa về phía bắc hay phía nam, từ 0 đến 90 độ. *Kinh độ* cho biết nó ở cách một đường số không bao xa về phía đông hay phía tây, từ 0 đến 180 độ. Đường số không chạy gần Greenwich ở London.

Sách cũ chia một độ thành 60 phút và một phút thành 60 giây. Nay phần lớn người ta viết *độ thập phân*, một con số có phần lẻ. Phía nam và phía tây mang dấu trừ. Vĩ độ đi trước. Điện thoại viết dấu chấm ở chỗ ta viết dấu phẩy, nên khi gõ toạ độ vào máy hãy dùng dấu chấm.

::: example ex:l5-04-to-decimal (Từ phút sang số thập phân)
Một bách khoa toàn thư đặt hồ Hoàn Kiếm ở Hà Nội tại 21° 01′ 44″ bắc [@wikihoankiem]. Tính bằng độ thập phân, đó là $21 + 1/60 + 44/3600 = 21.0289$. Cùng với kinh độ, điểm ấy là 21,0289; 105,8525. Đổi chỗ hai con số thì bạn đang đòi một vĩ độ 105 độ, thứ không hề có.
:::

## Một độ dài bao nhiêu?

Vòng quanh Trái Đất đi qua hai cực dài khoảng \qty{40000}{km}, và nó có 360 độ. Vậy một độ vĩ dài khoảng $40000 / 360 = 111$ kilômét, ở mọi nơi.

Kinh độ thì khác, như @fig:l5-04-degrees cho thấy. Mọi kinh tuyến gặp nhau ở hai cực. Ở xích đạo, hai kinh tuyến lệch nhau một độ cách nhau \qty{111}{km}. Càng lên phía bắc chúng càng khép lại, như những đường ngăn giữa các múi cam. Ở vĩ độ của Hà Nội khoảng ấy là \qty{104}{km}, ở London \qty{69}{km}, và ở cực thì chẳng còn gì.

::: figure fig:l5-04-degrees {fig=l5-04-degrees width=1 alt="(a) Một quả địa cầu với hai kinh tuyến đỏ gặp nhau ở cực. Những đoạn đỏ nằm giữa chúng ngắn dần từ xích đạo đến cực. (b) Các cột cho một độ kinh tính bằng kilômét: 111 ở 0 độ, 104 ở 21 độ, Hà Nội, 69 ở 51,5 độ, London, 56 ở 60 độ, 29 ở 75 độ, 0 ở 90 độ. Một đường đứt ở 111 là một độ vĩ."}
Một độ kinh co lại về phía hai cực, còn một độ vĩ hầu như không đổi. Các cột ở (b) được tính cho hình dạng Trái Đất mà các vệ tinh dùng [@wikilongitude].
:::

Quy tắc rất ngắn: lấy \qty{111}{km} của xích đạo nhân với cosin của vĩ độ.

::: example ex:l5-04-thousandth (Phần nghìn của một độ ở Hà Nội)
Một độ vĩ dài khoảng \qty{111}{km}, tức 111 000 mét. Phần nghìn của nó là $111000 \times 0.001 = 111$ mét, đi bộ mất một phút rưỡi. Vĩ độ của Hà Nội là 21°, và cosin của nó là 0,934. Vậy phần nghìn của một độ kinh ở đó là $111 \times 0.934 = 104$ mét.

Bây giờ là hai điểm trong một công viên. Điểm thứ hai có vĩ độ lớn hơn 0,003 và kinh độ lớn hơn 0,004. Nó nằm $3 \times 111 = 333$ mét về phía bắc và $4 \times 104 = 416$ mét về phía đông của điểm thứ nhất. Đường thẳng dài $\sqrt{333^2 + 416^2} = 533$ mét.
:::

Bảng này dành cho vĩ độ, và ở gần xích đạo thì dùng được cả cho kinh độ.

| Số chữ số lẻ | Ví dụ | Một bước của chữ số cuối | Cỡ bằng |
| --- | --- | --- | --- |
| 1 | 21,0 | \qty{11}{km} | một thị trấn |
| 2 | 21,03 | \qty{1.1}{km} | một ngôi làng |
| 3 | 21,029 | \qty{111}{m} | một dãy phố |
| 4 | 21,0289 | \qty{11}{m} | một ngôi nhà |
| 5 | 21,02889 | \qty{1.1}{m} | một bước dài |
| 6 | 21,028889 | \qty{0.11}{m} | một bàn tay |

**Mười phút.** Hãy chọn một nơi công cộng như một cây cầu, một cổng chợ hay một nhà ga. Ghi nó bằng lời, từ lớn đến nhỏ. Rồi tìm hai con số của nó trên bản đồ, và đếm xem bản đồ cho bao nhiêu chữ số lẻ. Đưa phần lời cho một người bạn mà không đưa con số. Người ấy có tìm ra nơi đó không?

::: check chk:l5-04-sea
Một danh sách cây ở Hà Nội có một điểm ở 105,8525; 21,0289 và một điểm khác ở 21,0289; −105,8525. Mỗi điểm sai ở chỗ nào?
:::

::: check chk:l5-04-walk-east
Bạn đi về phía đông dọc theo một vòng vĩ độ cho đến khi kinh độ tăng thêm 0,01. Ở thành phố nào quãng đường dài hơn, Hà Nội hay London? Ở mỗi nơi nó dài bao nhiêu?
:::
