---
title: Giới hạn của kính hiển vi quang học
source: content/B1-microbiology/01-seeing-microbes/03-the-limit-of-the-light-microscope.md
source_hash: "bcea5b9a"
translator: agent:b1-ch01
reviewed_by: ""
---

Hãy lấy một kính hiển vi tốt của phòng thí nghiệm ngày nay và nhỏ lên lam kính một giọt chứa một triệu *E. coli* sống. Chỉnh nét, rồi nhìn. Lúc đầu bạn thấy một trường nhìn trống, sáng đều. Bạn giảm đèn một chút. Giờ những đường viền xám mảnh hiện ra, vài đường đang cử động, như thể ai đó vẽ những cái que lên kính ướt bằng bút chì cứng. Các tế bào đã ở đó suốt từ đầu.

Thấu kính không có lỗi gì. Điều này trả lời tiên đoán thứ nhất của bạn: kính hiển vi đủ sắc nét, vậy mà bạn vẫn thấy chúng kém. Hai điều khác nhau quyết định một hình ảnh cho thấy gì.

## Đủ sắc nét, mà vẫn trống

Điều thứ nhất là [[resolution|độ phân giải]], bạn đã biết từ Tập C1. Đó là khoảng cách nhỏ nhất mà hai điểm vẫn còn trông như hai điểm. Với ánh sáng, nó vào khoảng bước sóng chia cho hai lần khẩu độ số, nên với ánh sáng lục và những vật kính thông dụng tốt nhất nó gần \qty{0.2}{\micro m} [@abbe1873]. Dưới giới hạn ấy, tăng [[magnification|độ phóng đại]] không giúp gì; nó chỉ làm cùng một vệt nhoè lớn thêm.

Thấu kính tốt nhất của van Leeuwenhoek tách được hai điểm cách nhau \qty{1.35}{\micro m} [@cocquyt2021]. Một cái que dài \qty{3}{\micro m} dài hơn thế, nên thấy được hình dạng của nó. Một [[light-microscope|kính hiển vi quang học]] hiện đại tốt hơn sáu lần. Vậy sao trường nhìn lại trống?

Bạn thấy một chữ đen trên trang này vì mực gửi đến mắt bạn ít ánh sáng hơn giấy. Hãy in chữ ấy màu trắng, và nó biến mất, dù mắt bạn tinh đến đâu. Điều thứ hai này là [[image-contrast>|độ tương phản]]: sự khác nhau về độ sáng giữa một vật và nền của nó. Để có một con số, hãy lấy độ sáng $I_b$ của nền và $I_c$ của tế bào:
$$ C = \frac{I_b - I_c}{I_b}. $$
Nói bằng lời: ở chỗ có tế bào, ánh sáng của nền bị thiếu đi bao nhiêu phần. Một tế bào sáng bằng nền có $C = 0$. Một tế bào không cho chút ánh sáng nào qua có $C = 1$.

::: example ex:b1-01-two-contrasts (Hai tế bào bằng con số)
Các số này do chúng tôi đặt ra. Trong một ảnh không có thuốc nhuộm, nền có độ sáng 200 và tế bào có độ sáng 190. Vậy
$$ C = \frac{200 - 190}{200} = 0.05. $$
Sau khi nhuộm, tế bào có độ sáng 40:
$$ C = \frac{200 - 40}{200} = 0.80. $$
Hai ảnh có cùng độ phân giải. Ảnh thứ hai có độ tương phản gấp mười sáu lần, và chỉ ở ảnh thứ hai bạn mới đếm tế bào dễ dàng.
:::

## Một tế bào mà ánh sáng khó phân biệt với nước

Vì sao vi khuẩn trong đến thế? Lá cây màu lục vì các sắc tố của nó nuốt ánh sáng đỏ và lam. Phần lớn phân tử trong *E. coli* không nuốt chút ánh sáng nhìn thấy nào: nước không, protein không, DNA cũng không. Ánh sáng đi vào tế bào lại đi ra ở phía bên kia với gần như trọn cường độ.

Nhưng có một điều đã đổi. Ánh sáng đi qua vật chất chậm hơn đi qua khoảng không. Con số cho biết chậm hơn bao nhiêu là *chiết suất* $n$. Với nước nó khoảng 1,333. Vi khuẩn là nước có nhiều protein và các chất khác bên trong, và càng nhiều chất thì chiết suất càng cao.

::: example ex:b1-01-late-by-a-tenth (Ánh sáng sau một tế bào trễ bao nhiêu?)
Trong *E. coli*, mỗi mililít tế bào có khoảng \qty{300}{mg} vật chất khô. Mỗi gam trong một mililít nâng chiết suất lên khoảng 0,175 [@oldewurtel2021]. Vậy chiết suất của tế bào khoảng
$$ n = 1.333 + 0.300 \times 0.175 = 1.386. $$
Hai sóng cùng xuất phát. Một sóng đi qua \qty{1}{\micro m} tế bào, sóng kia đi qua \qty{1}{\micro m} nước bên cạnh. Sóng thứ nhất tụt lại một đoạn bằng bề dày nhân với hiệu của hai chiết suất:
<!-- bhb:allow U003 s is a distance here, by which the light falls behind -->
$$ s = 0.053 \times \qty{1000}{nm} = \qty{53}{nm}. $$
Ánh sáng lục có bước sóng \qty{550}{nm}. Vậy ánh sáng sau tế bào trễ $53/550 = 0.096$ của một sóng, khoảng một phần mười.
:::

Trễ một phần mười sóng, và mạnh như trước: đó là toàn bộ dấu vết mà một tế bào trong suốt để lại trên ánh sáng. @fig:b1-01-phase-wave cho thấy điều đó. Mắt bạn đo độ mạnh của ánh sáng. Nó không phân biệt được một sóng đến trễ với một sóng đến đúng lúc. Vậy thông tin có trong ánh sáng, mà bạn thì không thấy được.

::: figure fig:b1-01-phase-wave {fig=b1-01-phase-wave width=1 alt="Hai hình vẽ. Hình a: hai sóng chạy từ trái sang phải với cùng chiều cao. Sóng trên chỉ đi qua nước. Sóng dưới đi qua một khối xám, là tế bào dày một micrômét, và ra khỏi đó với cùng chiều cao nhưng hơi tụt lại: một vạch đỏ ngắn đánh dấu độ trễ. Hình b: hai trường nhìn tròn có cùng một tế bào hình que. Ở trường trên, nền sáng, chỉ thấy một đường viền mờ. Ở trường dưới, tương phản pha, tế bào sẫm trên nền xám."}
Một tế bào trong suốt làm ánh sáng trễ đi mà không làm nó yếu đi. (a) Hai sóng ánh sáng lục, một sóng qua nước và một sóng qua tế bào dày \qty{1}{\micro m}. Các độ dài dọc đường đi vẽ đúng tỉ lệ. Sau tế bào, sóng có cùng chiều cao và đến trễ một phần mười sóng. (b) Cùng tế bào ấy trong kính hiển vi thường, gọi là nền sáng, và với tương phản pha. Hình vẽ.
:::

## Biến độ trễ thành bóng tối

Đầu những năm 1930, Frits Zernike, một nhà vật lí ở Groningen, tìm ra cách làm cho độ trễ hiện ra. Một vật kính gom hai loại ánh sáng: phần đi thẳng, và phần nhỏ bị tế bào bẻ lệch sang bên. Ở phía sau vật kính, hai phần này đi qua những chỗ khác nhau. Zernike đặt ở đó một vòng mỏng, đúng chỗ của ánh sáng đi thẳng. Vòng ấy dịch ánh sáng này đi một phần tư sóng và làm nó yếu bớt. Khi hai phần gặp lại nhau trong ảnh, chúng không còn cộng thành độ sáng như trước: ở chỗ có tế bào, chúng triệt bớt nhau, và tế bào trông sẫm trên nền xám. Đó là **hiển vi tương phản pha**. Nó không cần thuốc nhuộm, nên tế bào vẫn sống trong lúc bạn nhìn.

::: definition def:b1-01-phase-contrast (Hiển vi tương phản pha) {lean="none: a definition of a method of observation, with no mathematical statement to check"}
**Hiển vi tương phản pha** là hiển vi quang học có một vòng trong vật kính, biến độ trễ nhỏ của ánh sáng sau một vật trong suốt thành sự khác nhau về độ sáng.
:::

Năm 1932 Zernike trình bày nó với hãng Zeiss ở Jena. Về sau ông kể lại lời một người có vị trí cao ở đó: "Nếu cái này có chút giá trị thực tế nào, thì chính chúng tôi đã phát minh ra nó từ lâu rồi" [@zernike1955]. Giải Nobel Vật lí đến vào năm 1953. Ngày nay gần như phòng thí nghiệm nào nuôi vi sinh vật cũng có một vật kính như thế.

Với nó bạn thấy vi khuẩn sống bơi, lớn lên và phân chia. Bạn còn thấy bên trong không đồng đều. Vùng có DNA, gọi là [[nucleoid>|thể nhân]], chứa ít protein và các chất khác hơn phần còn lại, nên nó làm ánh sáng trễ ít hơn và trông nhạt hơn. Điều này khớp với các phép đo chiết suất của cả hai phần [@valkenburg1984].

Tương phản pha cũng có cái giá của nó. Một viền sáng, gọi là quầng, chạy quanh mỗi tế bào và không phải là một phần của tế bào. Vật dày biến thành một mê cung sáng tối. Và giới hạn \qty{0.2}{\micro m} không hề nhúc nhích, vì cái vòng thay đổi độ tương phản chứ không thay đổi độ phân giải.

::: check chk:b1-01-white-on-white
Trong các thay đổi sau, cái nào giúp độ phân giải, cái nào giúp độ tương phản, và cái nào không giúp cả hai: ánh sáng lam thay cho ánh sáng lục, một thị kính mạnh gấp đôi, một thuốc nhuộm, một vòng tương phản pha?
:::

::: check chk:b1-01-same-index
Có người cho vi khuẩn vào một thứ sirô protein vô hại có chiết suất 1,386. Họ sẽ thấy gì với tương phản pha?
:::
