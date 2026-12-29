---
title: Chiếc lá trả bao nhiêu cho một phân tử đường
source: content/M2-metabolism/08-sugar-from-air/04-what-a-sugar-costs-a-leaf.md
source_hash: "ba1e0c16"
translator: agent:m2-ch08
reviewed_by: ""
---

Hãy đặt một gam glucose lên cân nhà bếp, một nhúm nhỏ như đầu thìa cà phê. Để làm ra nó, chiếc lá phải làm đầy rồi làm rỗng khoảng 50 gam ATP. Nó không có sẵn 50 gam ATP. Nó làm đầy đi làm đầy lại cũng những phân tử ấy.

## Tờ hoá đơn

Hãy đọc các con số trên hình cột mốc, @fig:m2-08-three-turns. Mỗi 3-phosphoglycerate lấy một ATP và một NADPH trên đường tới một triose phosphate, và có sáu phân tử như thế. Mỗi ribulose 5-phosphate lấy một ATP, và có ba phân tử.

| | carbon dioxide | ATP | NADPH |
| --- | --- | --- | --- |
| một vòng | 1 | 3 | 2 |
| một triose phosphate (ba vòng) | 3 | 9 | 6 |
| một glucose (sáu vòng) | 6 | 18 | 12 |

Sổ sách cho một triose, với các điện tích như chúng có ở gần pH 7, đọc là

$$ \mathrm{3\,CO_2 + 5\,H_2O + 9\,ATP^{4-} + 6\,NADPH \rightarrow C_3H_5O_6P^{2-} + 9\,ADP^{3-} + 8\,HPO_4^{2-} + 6\,NADP^+ + 3\,H^+}. $$

Tám phosphate trở lại chứ không phải chín. Phosphate thứ chín rời đi trong triose phosphate. Khi triose thành sucrose ở ngoài lục lạp, phosphate này được thả ra và phải được gửi trở lại, nếu không lục lạp sẽ thiếu nó.

::: example ex:m2-08-gram-of-glucose (50 gam ấy từ đâu ra)
*Glucose.* Một gam là $1.00/180 = 0.00556$ mol.

*ATP.* Cần $18 \times 0.00556 = 0.100$ mol. Với \qty{507}{g/mol} thì đó là $0.100 \times 507 = 50.7$ gam.

*Electron.* $12 \times 0.00556 = 0.0667$ mol NADPH, chúng mang số mol electron gấp đôi. Chúng được lấy từ nước, và phần ấy của câu chuyện thuộc về Tập P2.
:::

## Bao nhiêu năng lượng ở lại

Chu trình này có phải một món hời không? Hãy so những gì đi vào với những gì bạn lấy lại được khi đốt phân tử đường. Các con số đến từ Chương 2 và 3.

::: example ex:m2-08-share-stored (Phần năng lượng được giữ lại trong glucose)
*Vào, dưới dạng electron.* Một mol NADPH đưa hai electron của nó cho oxygen có thể cho khoảng 220 kilôjun. Mười hai mol: $12 \times 220 = 2640$ kilôjun.

*Vào, dưới dạng ATP.* Ở trạng thái chuẩn, một mol cho 30,5 kilôjun. Mười tám mol: $18 \times 30.5 = 549$ kilôjun.

*Ra.* Một mol glucose, đốt với oxygen, cho 2 840 kilôjun ở trạng thái chuẩn [@nelson2021].

*Phần giữ lại.* $2640 + 549 = 3189$ và $2840/3189 = 0.89$. Vậy khoảng chín phần mười ở lại.

*Các điều kiện.* Mọi điều này đúng cho pH 7, 25 °C và 1 mol mỗi lít của từng chất, với NADPH tính như NADH. Trong tế bào sống, ATP cho nhiều hơn, khoảng 50 đến 65 kilôjun. Nếu chỉ đổi các giá này, phần giữ lại là $2840/(2640 + 18 \times 50) = 0.80$ và $2840/(2640 + 18 \times 65) = 0.75$.
:::

Bassham và cộng sự đã tự làm phép tính này năm 1954 và ra 0,88 [@bassham1954]. Đó là phần từ ATP và NADPH tới đường, không phải từ ánh nắng tới đường. Phần lớn ánh sáng đã mất trước đó, và Tập P2 có bản kê ấy.

Hãy nhìn hai phần của tờ hoá đơn. Năm phần sáu năng lượng đến dưới dạng electron. ATP là phần nhỏ, và chính nó làm cho chu trình đi theo một chiều.

## Một enzyme chậm trong một đám đông

Tập M1 đã cho bạn tốc độ của rubisco rau chân vịt: khoảng 3 lượt mỗi giây ở mỗi trung tâm hoạt động khi có dư carbon dioxide, và khoảng 1,2 trong lá dưới không khí ngày nay. Enzyme đứng giữa trong 1 942 enzyme đã đo làm khoảng 10 lượt [@bareven2011]. Và rubisco đứng ở nơi mà cả dòng carbon phải đi qua. Vậy làm sao chiếc lá cố định đủ carbon? Nó giữ cả một đám đông.

::: estimate est:m2-08-rice-leaf (Có bao nhiêu rubisco trong một chiếc lá lúa?)
*Số đo.* Lá non của lúa, *Oryza sativa*, chứa 468,7 miligam nitrogen trong rubisco trên mỗi mét vuông. Đó là 27 phần trăm toàn bộ nitrogen trong lá [@salessesmith2025].

*Từ nitrogen tới protein.* Protein có khoảng 16 phần trăm là nitrogen, nên một gam nitrogen ứng với 6,25 gam protein: $0.4687 \times 6.25 = 2.93$ gam rubisco.

*Từ gam tới trung tâm hoạt động.* Mỗi mol trung tâm hoạt động đi cùng 67 000 gam. Vậy $2.93/67000 = 0.0000437$ mol, tức là 43,7 micromol trung tâm hoạt động dưới mỗi mét vuông.

*Từ trung tâm hoạt động tới carbon.* Với 1,2 lượt mỗi giây: $43.7 \times 1.2 = 52.4$ micromol carbon dioxide trên mỗi mét vuông trong mỗi giây.

*Đọc cẩn thận.* Đây là mức lớn nhất enzyme có thể làm nếu tất cả đều làm việc. Trong ánh sáng yếu, hay khi khí khổng khép một nửa, lá cố định ít hơn nhiều.
:::

Trong một cuộc khảo sát các cây có lá không có máy bơm carbon dioxide, rubisco giữ trung bình 23 phần trăm nitrogen của lá [@salessesmith2025]. Với một chiếc lá, đó là cái giá cao. Nitrogen là thứ mà cây trên nhiều cánh đồng bị thiếu. Ngô, *Zea mays*, xoay xở được với 8,5 phần trăm. Nó bơm carbon dioxide tới rubisco của mình, và Tập P2 cho thấy bằng cách nào.

::: check chk:m2-08-double-speed
Giả sử một rubisco làm nhanh gấp đôi ở cùng lượng carbon dioxide và vẫn cẩn thận với oxygen như cũ. Một chiếc lá lúa có thể làm gì với nó? Hãy kể hai cách.
:::

## "Phản ứng tối" cần ánh sáng

Năm 1947 Benson và Calvin viết về "các phản ứng tối của quang hợp", và cái tên ở lại trong nhiều sách giáo khoa. Nó muốn nói rằng không bước nào của chu trình tự nhận ánh sáng. Điều đó đúng. Nhưng cái tên khiến bạn nghĩ tới một chu trình quay vào ban đêm, và nó không quay lúc ấy.

Hai điều làm nó dừng. Điều thứ nhất bạn đã thấy trong @fig:m2-08-transients: không có ánh sáng thì không có ATP và NADPH nào được làm ra trong lục lạp, và phần đang có không đủ lâu. Điều thứ hai là một bộ công tắc. Bốn enzyme của chu trình mang những cặp nguyên tử sulfur có thể khoá lại thành một [[disulfide-bond|liên kết disulfide]]. Dưới ánh sáng, electron từ phía sáng đi qua một protein nhỏ, *thioredoxin*, và mở các liên kết này. Trong tối, các liên kết đóng lại, và các enzyme chậm đi hoặc dừng hẳn [@michelet2013]. Vậy trong một chiếc lá thật, chu trình chạy khi có ánh sáng, và chỉ chạy thêm một lúc ngắn sau đó.

## Ngày và đêm

Lá kiếm vào ban ngày và tiêu suốt cả ngày đêm. Rễ, hoa và quả của cây cũng tiêu, mà chúng không tự cố định được carbon. @fig:m2-08-day-and-night cho thấy đường của một ngày được chia ra trên 24 giờ như thế nào.

::: figure fig:m2-08-day-and-night {fig=m2-08-day-and-night width=1 alt="Cùng một mẩu tế bào lá, ban ngày và ban đêm, với một lục lạp ở bên trái. Ban ngày chu trình Calvin quay trong lục lạp. Triose phosphate của nó đi hai lối: lên trên vào bào tương, nơi chúng thành sucrose, và xuống dưới vào một hạt tinh bột lớn. Ban đêm chu trình đứng yên. Hạt tinh bột nhỏ, và maltose cùng glucose rời nó sang bào tương, nơi chúng thành sucrose. Cả ngày lẫn đêm sucrose đi tiếp tới phần còn lại của cây."}
Một chiếc lá ban ngày và ban đêm. Chu trình chỉ kiếm được khi có ánh sáng. Cây được nuôi vào mọi giờ, vì một phần đường của ban ngày chờ sẵn dưới dạng tinh bột.
:::

Ban ngày, một phần triose phosphate rời lục lạp để đổi lấy phosphate. Trong bào tương nó thành *sucrose*, loại đường trong bếp nhà bạn, và đi tới phần còn lại của cây. Một phần khác ở lại trong lục lạp và thành *tinh bột*, một kho không tan. Ở cây cỏ nhỏ *Arabidopsis thaliana*, có tới một nửa carbon của ban ngày đi lối này [@streb2012].

Ban đêm, tinh bột được tháo ra. Maltose và glucose rời lục lạp, và sucrose được làm từ chúng [@streb2012]. Tới bình minh, *Arabidopsis* đã dùng khoảng 95 phần trăm tinh bột của nó, với tốc độ đều. Tắt đèn sớm vài giờ, và cây dùng tinh bột chậm hơn ngay từ giờ đầu, sao cho nó đủ tới bình minh thường lệ [@graf2010]. Những cây có đồng hồ bên trong bị hỏng thì hết tinh bột quá sớm. Bạn sẽ gặp lại tinh bột và người anh em của nó là glycogen ở Chương 9, Tạo và dự trữ glucose.

::: check chk:m2-08-early-dusk
Một cây có tinh bột cho 12 giờ đêm. Trời tối sớm 4 giờ. Cây phải giảm tốc độ dùng tinh bột theo hệ số nào, nếu kho của nó lúc ấy bằng ba phần tư kho thường lệ?
:::
