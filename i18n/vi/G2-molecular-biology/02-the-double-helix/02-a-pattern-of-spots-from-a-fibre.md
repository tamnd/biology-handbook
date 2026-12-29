---
title: Một mẫu vết từ một sợi kéo
source: content/G2-molecular-biology/02-the-double-helix/02-a-pattern-of-spots-from-a-fibre.md
source_hash: "8a4c15b9"
translator: agent:g2-ch02
reviewed_by: ""
---

Nhúng một cây kim thuỷ tinh vào khối gel DNA đặc rồi kéo ra thật chậm. Một sợi đi theo, mảnh như tơ nhện, và hàng triệu phân tử nằm dọc theo nó, cạnh nhau. Treo sợi ấy trong không khí ẩm, trong một chùm tia X mảnh, và đợi nhiều giờ. Trên tấm phim phía sau, bạn không thấy một phân tử nào. Bạn thấy một chữ thập gồm những vết đen, với hai vết cong đậm ở xa phía trên và phía dưới.

Bạn đã gặp những bức ảnh như vậy trong Tập M1. Cái gì trở lại sau những khoảng cách cố định trong sợi thì cho những vết ở khoảng cách cố định trên phim. Hai khoảng ấy đi ngược nhau: một khoảng lặp *nhỏ* trong sợi ném các vết của nó ra *xa* tâm, còn một khoảng lặp lớn cho những vết gần nhau. Với quy tắc này bạn lấy được ba phép đo từ tấm phim.

## Ba phép đo trong một bức ảnh

Trong @fig:g2-02-fibre, một chuỗi xoắn đứng bên trái, và bên phải là mẫu vết mà một chuỗi xoắn như thế cho ra. Các vết nằm trên những dòng ngang, và ta đếm chúng từ giữa ra.

::: figure fig:g2-02-fibre {fig=g2-02-fibre width=1 alt="Hai hình vẽ. Bên trái là một chuỗi xoắn kép gồm hai dải mảnh, với một quả cầu xám cho mỗi phosphate. Ba số đo được ghi: một vòng đầy đủ cao 3,4 nanomet, bậc từ quả cầu này đến quả cầu kế là 0,34, và các quả cầu nằm cách đường giữa 1,0. Bên phải là một mẫu vết đen trên những dòng ngang, phía trên và phía dưới tâm giống nhau. Các vết lùi dần ra ngoài từ dòng 1 đến dòng 5 và tạo thành một chữ thập. Dòng 4 trống. Trên dòng 10 có một vết đậm nằm ngay trên đường giữa."}
Trái: một chuỗi xoắn kép với các số đo của sợi ướt, vẽ đúng tỉ lệ. Phải: mẫu vết mà máy tính tính ra cho các phosphate của chuỗi xoắn này. Vết lớn hơn là vết đậm hơn, và chữ thập nhạt dẫn mắt bạn. Tấm phim năm 1952 cho thấy các vết trên cùng những dòng ấy, nhoè thành những vết cong.
:::

*Chiều cao của một vòng.* Các dòng cách đều nhau. Vậy có cái gì đó trở lại đều đặn dọc theo sợi, cứ mỗi \qty{3.4}{nm}. Với một chuỗi xoắn, đó là *bước xoắn*, chiều cao của một vòng đầy đủ.

*Bậc.* Trên dòng 10 có một vết đậm nằm chính giữa, thẳng phía trên tâm. Nó đến từ cái gì đó nằm gần nhau hơn bước xoắn mười lần: \qty{0.34}{nm}. Những base phẳng nằm chồng lên nhau như đồng xu khớp tốt với con số này.

*Bán kính.* Các vết trên các dòng 1, 2 và 3 lùi dần ra ngoài và tạo nên hai cánh của chữ thập. Francis Crick cùng những người khác, và Alexander Stokes ở London, đã tính ra rằng một chuỗi xoắn cho một chữ thập như thế. Các vết nằm cách đường giữa bao xa thì cho biết chuỗi xoắn rộng bao nhiêu. Câu trả lời là khoảng \qty{1.0}{nm} từ trục, đối với những nguyên tử phosphorus nặng. Vậy các phosphate ở phía ngoài, và cả phân tử dày khoảng \qty{2.0}{nm}.

::: example ex:g2-02-turn-and-step (Từ các vết đến chuỗi)
Bước xoắn là \qty{3.4}{nm} và bậc là \qty{0.34}{nm}. Bao nhiêu base làm thành một vòng, và hai phosphate kế nhau trên một chuỗi cách nhau bao xa?

*Số base trong một vòng.* Con số là $3.4/0.34 = 10$. Vậy mỗi base xoay so với base bên dưới một phần mười vòng tròn, 36 độ.

*Từ phosphate đến phosphate.* Các phosphate nằm cách trục \qty{1.0}{nm}. Từ cái này đến cái kế, bạn đi một phần mười đường vòng, $2\pi \times 1.0/10 = 0.628$ nanomet, và lên một bậc. Hai đoạn ấy vuông góc với nhau, nên định lí Pythagoras cho khoảng cách tính bằng nanomet: $\sqrt{0.628^2 + 0.34^2} = 0.71$. Franklin và Gosling cũng cho \qty{0.71}{nm} [@franklin1953].
:::

## Dòng không có mặt

Bây giờ hãy tìm dòng 4 trong mẫu vết. Nó trống, và một chỗ trống có thể kể nhiều như một vết.

Dòng 4 thuộc về một khoảng lặp bằng một phần tư bước xoắn. Hãy nghĩ đến một sóng có bước sóng bằng một phần tư vòng. Các nguyên tử của một chuỗi phát nó ra. Một chuỗi thứ hai, dời lên dọc theo chuỗi thứ nhất, phát ra cùng sóng ấy, dời đi cùng khoảng ấy. Giả sử khoảng dời là ba phần tám bước xoắn. Tính theo đơn vị một phần tư vòng, đó là một sóng rưỡi. Khi ấy đỉnh của sóng này rơi vào đáy của sóng kia, và hai sóng triệt tiêu nhau. Dòng 4 tối đi.

Vậy có nhiều hơn một chuỗi. Và chuỗi thứ hai dời đi ba phần tám vòng chứ không phải một nửa. Nhìn từ bên cạnh, giữa hai chuỗi có ba phần tám bước xoắn ở phía này và năm phần tám ở phía kia. Phân tử có một rãnh hẹp và một rãnh rộng.

::: definition def:g2-02-double-helix (Chuỗi xoắn kép) {lean="none: a term for the shape of a molecule"}
**Chuỗi xoắn kép** của DNA gồm hai chuỗi nucleotide quấn quanh một trục chung. Đường và phosphate nằm phía ngoài, các base phẳng xếp chồng bên trong. Ở dạng ướt thường gặp, gọi là dạng B, cả hai chuỗi quay sang phải, như ren của một cái đinh vít thông thường.
:::

::: evidence ev:g2-02-wet-fibre (Hình dạng nào khớp với mẫu vết?)
*Câu hỏi.* Các chuỗi DNA được sắp đặt thế nào trong một sợi ướt?

*Mỗi ý tưởng tiên đoán gì.* Linus Pauling và Robert Corey đã đề nghị ba chuỗi, với các phosphate ở giữa và các base ở phía ngoài. Khi ấy các vết của những dòng đầu nằm xa ra ngoài. Với các phosphate ở phía ngoài, cách trục \qty{1.0}{nm}, chúng nằm gần vào hơn.

*Phương pháp.* Rosalind Franklin và Raymond Gosling dùng DNA từ tuyến ức của bê, dưới dạng muối natri, và điều chỉnh độ ẩm của không khí [@franklin1953].

*Đối chứng.* Khô hơn, ở độ ẩm khoảng 75 phần trăm, cùng sợi ấy cho mẫu vết sắc nét của một tinh thể, dạng A. Ướt hơn, nó dài thêm gần một phần ba và cho chữ thập, dạng B. Sự đổi dạng đi được cả hai chiều, nên không có gì bị phá huỷ.

*Kết quả.* Ở dạng B, bước xoắn là \qty{3.4}{nm}, bậc là \qty{0.34}{nm}, và các phosphate nằm cách trục khoảng \qty{1.0}{nm}. Dòng 4 vắng mặt.

*Loại trừ.* Những chuỗi có phosphate ở giữa.

*Còn bỏ ngỏ.* Một chuỗi xoắn và ảnh trong gương của nó cho cùng những vết, nên mẫu vết không nói nó quay về phía nào. Nó không nói các base gặp nhau ra sao. Và hai tác giả không đi xa hơn chữ "có lẽ hai" chuỗi.
:::

Điều này chỉ đúng với bê thôi sao? Trong bài báo ngay bên cạnh, Maurice Wilkins, Alexander Stokes và Herbert Wilson cho thấy cùng chữ thập ấy với DNA của vi khuẩn, của một phage, của lúa mì, lợn và cá trích [@wilkins1953]. Lượng các base khác nhau giữa các loài này, còn hình dạng thì không. Vậy mọi thứ tự base phải vừa vào hình dạng ấy. Mục tiếp theo dùng điều kiện khắt khe này.

## Những con số này là của ai

Các phép đo của mục này đến từ King's College London, của Franklin và Gosling và của Wilkins, Stokes và Wilson. Watson và Crick, ở Cambridge, đã xem một bức ảnh của Franklin và Gosling và một bản báo cáo có các con số của Franklin trước khi có gì được in ra, và không ai hỏi ý Franklin [@cobb2023]. Bài báo đầu tiên của hai người chỉ nói rằng họ được gợi ý bởi hiểu biết về nét chung của những kết quả chưa công bố từ London. Năm 1954 Crick và Watson viết rằng không có các dữ liệu này thì cấu trúc của họ "rất khó có, nếu không phải là không thể" [@crick1954].

Hai nhà sử học đã đọc các bức thư gọi Franklin là một thành viên ngang hàng của nhóm bốn người đã tìm ra chuỗi xoắn kép [@cobb2023]. Tập F9 kể nhiều hơn về những con người ấy.

Một mẫu vết như thế không phải là ảnh của một phân tử. Nó trả lời một câu hỏi: mô hình này có cho ra những vết này không? Nhiều mô hình có thể qua được. Khối lượng riêng của sợi chẳng hạn hợp với hai chuỗi hoặc ba, chừng nào bạn chưa biết trong đó có bao nhiêu nước (bạn có thể tự tính trong phần bài tập). Tấm phim cho cái khung. Thứ lấp đầy khung phải đến từ hình dạng của các base.

::: check chk:g2-02-wider-lines
Một sợi khác cho những dòng cách nhau gấp đôi so với DNA ướt, và vết đậm nằm trên dòng 5. Bước xoắn, bậc và số đơn vị trong một vòng là bao nhiêu?
:::

::: check chk:g2-02-half-a-turn
Giả sử chuỗi thứ hai dời đi đúng một nửa bước xoắn. Dòng nào trong các dòng 1 đến 5 sẽ biến mất? Hai rãnh sẽ trông thế nào?
:::
