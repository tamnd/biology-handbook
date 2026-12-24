---
title: Nồng độ là số đếm chia cho thể tích
source: content/F1-biology-by-the-numbers/05-counting-molecules/02-concentration-is-count-over-volume.md
source_hash: 02f7bf14
translator: agent:f1-ch05
reviewed_by: ""
---

Một [[concentration>]] không phải là một số đếm phân tử. Nó là một số đếm phân tử chia sẻ trên một thể tích: bấy nhiêu cho mỗi lít. Hai cốc nước ngọt pha ở cùng một nồng độ thì có vị như nhau, nhưng một cốc lớn giữ nhiều phân tử đường hơn một cốc nhỏ, vì nó giữ nhiều hơn cùng một thức uống. Nồng độ ấn định các phân tử chen chúc đến mức nào, và thể tích ấn định có bao nhiêu phân tử. Để đạt tới một số đếm, bạn cần cả hai.

Hãy viết điều này thành một hệ thức ngắn. Một nồng độ $c$ là một lượng chất, tính bằng mol, chia cho thể tích mà nó nằm trong. Một lượng chất là một số đếm phân tử chia cho số Avogadro, từ cây cầu của @sec:the-counting-bridge. Ghép hai cái lại, và số đếm phân tử trong một thể tích $V$ ở một nồng độ $c$ là
$$ N = c \, V \, \const{N_A}. $$ {#eq:f1-05-count}
Dòng này là toàn bộ bộ máy của chương. Để tìm có bao nhiêu phân tử hiện diện, hãy nhân nồng độ với thể tích và với số Avogadro. Để đi theo chiều kia, hãy chia: một số đếm $N$ trong một thể tích $V$ là một nồng độ
$$ c = \frac{N}{V \, \const{N_A}}. $$ {#eq:f1-05-conc}
Nồng độ chỉ quan tâm tới sự chen chúc, nên nó như nhau trong một thùng lớn và trong một tế bào đơn lẻ. Số đếm phụ thuộc vào thể tích, nên nó đổi từ cái thùng sang cái tế bào. Đây là vì sao cùng một thuốc thử ở cùng một nồng độ lại là hàng triệu phân tử trong một ống nghiệm và một nhúm trong một vi khuẩn.

@fig:f1-05-molar-to-copies, mà bạn sẽ gặp đầy đủ ở @sec:from-molar-to-copies, vẽ hai vế của @eq:f1-05-count: một nồng độ trên một trục và một số đếm trên trục kia, nối bởi thể tích của tế bào. Hiện giờ hãy nắm lấy hình dạng của hệ thức. Một số đếm là một nồng độ nhân một thể tích. Giảm một nửa thể tích thì bạn giảm một nửa số đếm, ở cùng nồng độ. Đây là cái bẫy khi đọc một nồng độ như một số đếm phân tử: thể tích ẩn bên trong nó, và một tế bào thì nhỏ.

Mắt là một máy đếm kém, và một hoạt động tại nhà cho thấy vì sao. Phẩm màu thực phẩm là một thuốc nhuộm ở một nồng độ đã biết, và nước pha loãng nó. Mỗi lần pha loãng gấp mười cắt nồng độ đi mười lần, nên theo @eq:f1-05-count nó cắt số đếm trong một giọt đi mười lần. Màu nhạt đi rồi biến mất. Điểm mấu chốt của hoạt động là các phân tử thuốc nhuộm không biến mất khi màu biến mất: số đếm vẫn còn lớn rất lâu sau khi mắt gọi nước là trong.

::: lab lab:f1-05-dilution (Pha loãng một thuốc nhuộm cho đến khi màu biến mất) {kind=home kit=kitchen hazard=0 minutes=30 replicates=3 control="một cốc nước lã trong đặt cạnh hàng, để so màu" people=none}
Hãy nhỏ một giọt phẩm màu thực phẩm vào một cốc trong và đổ đầy nước. Đây là cốc một. Lấy một thìa từ cốc một sang một cốc thứ hai và đổ đầy nước: cốc hai, loãng hơn mười lần. Cứ thế tiếp tục, múc một thìa từ mỗi cốc sang cốc kế, chừng tám cốc. Đặt một cốc nước lã ở cuối để so. Hãy ghi lại cốc mà tại đó bạn không còn thấy màu nữa. Giờ hãy lập luận với @eq:f1-05-count: một phẩm màu thực phẩm đậm gần \qty{1}{mM} trong lọ, và một giọt khoảng \qty{0.05}{mL}, nên cốc đầu tiên giữ một số đếm phân tử thuốc nhuộm khổng lồ. Mỗi cốc chia số đếm đó cho mười. Hãy tính ra sơ bộ còn bao nhiêu phân tử thuốc nhuộm trong một giọt của cốc đầu tiên mà bạn gọi là trong. Bạn sẽ thấy nó vẫn còn ở mức hàng nghìn tỷ. Màu biến mất rất lâu trước khi các phân tử biến mất.

::: safety
Không có gì từ hoạt động này được ăn hay uống. Phẩm màu thực phẩm làm ố vải và da, nên hãy làm trên bồn rửa và mặc tạp dề. Hãy đổ các cốc đi và rửa tay sau đó.
:::
:::

::: check chk:f1-05-same-c-different-n
Hai tế bào nằm trong cùng một giọt môi trường, nên ở cùng nồng độ của một loại đường. Một tế bào có thể tích gấp đôi tế bào kia. Tế bào nào giữ nhiều phân tử đường hơn, và gấp bao nhiêu lần?
:::

::: check chk:f1-05-rearrange
Hãy viết @eq:f1-05-count thành lời. Rồi hãy nói, không dùng số, điều gì xảy ra với số đếm phân tử trong một tế bào nếu nồng độ giữ nguyên nhưng tế bào lớn lên gấp đôi thể tích của nó.
:::

::: check chk:f1-05-colour-gone
Trong hoạt động pha loãng màu biến mất ở một cốc nào đó, nhưng @eq:f1-05-count nói giọt vẫn còn giữ nhiều phân tử thuốc nhuộm. Hãy giải thích khoảng cách giữa cái mắt thấy và cái số đếm là.
:::
