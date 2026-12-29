---
title: Cây kim tự làm ra đống cỏ của mình
source: content/F7-laboratory-methods/09-copying/01-a-needle-that-makes-its-own-haystack.md
source_hash: "59cf5b73"
translator: agent:f7-ch09
reviewed_by: ""
---

Hãy in hệ gene của một người thành sách, mỗi trang 3 200 chữ. Sách có một triệu trang. Đóng thành từng quyển 500 trang thì được 2 000 quyển, một thư viện làng tươm tất mà trong đó chỉ có bốn chữ cái. Bây giờ hãy tìm một đoạn 200 chữ.

Thư viện có mục lục. Một ống DNA thì không. Và ống ấy chứa DNA của nhiều nghìn tế bào, đã gãy thành mảnh và trộn lẫn.

## Quá ít để nhìn thấy

Giả sử có ai đó nhặt được đúng mảnh ấy cho bạn. Bạn có nhìn thấy nó không?

::: estimate est:f7-09-visible-band (Một phân tử phải nhân đôi bao nhiêu lần thì bạn mới thấy một vạch?)
Một cặp base có khối lượng khoảng \qty{650}{g/mol}. Vậy một mảnh 200 cặp base nặng
$$ \frac{200 \times \qty{650}{g/mol}}{\const{N_A}} = \qty{2.2e-19}{g}. $$

Một vạch trong gel cần khoảng một nanôgam DNA thì mắt mới thấy được với một thuốc nhuộm thông thường. Đó là một con số tròn dùng cho ước lượng này. Một nanôgam của mảnh ấy chứa $\frac{\qty{1e-9}{g}}{\qty{2.2e-19}{g}} = 4.5 \times 10^9$ phân tử. Phải nhân đôi bao nhiêu lần để đi từ một đến con số này? Lôgarit cơ số 2 trả lời: $\log_2 (4.5 \times 10^9) = 32$.
:::

Một phân tử thì vô vọng: nó thiếu bốn tỉ lần. Nhưng nếu biết nhân đôi thì bốn tỉ lại ở rất gần.

Tế bào vẫn nhân đôi DNA của nó. Nó có một enzyme cho việc này, *DNA polymerase*. Bạn đã gặp enzyme ấy ở Chương 9 của Tập F1, kẻ nhanh nhẹn viết một nghìn chữ mỗi giây. Nó chạy dọc một mạch và đặt đối diện mỗi chữ cái chữ bắt cặp với chữ ấy. Nếu bạn thả nó vào thư viện của mình, bạn được hai thư viện, và việc tìm kiếm vẫn khó như trước.

Bạn cần một cách để nói: *hãy chép đoạn này, và để yên phần còn lại.*

## Một enzyme không biết bắt đầu

Cách ấy đến từ một điểm yếu của enzyme. DNA polymerase không thể khởi đầu trên một mạch trần. Nó chỉ có thể kéo dài một mạch đã có sẵn và đang bắt cặp với mạch cần chép.

Để thấy điều gì suy ra từ đó, bạn cần thêm một sự thật nữa về DNA. Một mạch có chiều, như một dòng chữ có chiều. Hai đầu của nó khác nhau, và các nhà hoá học gọi chúng là đầu 5' và đầu 3', đọc là "năm phẩy" và "ba phẩy". Trong mạch kép, hai dòng chạy ngược chiều nhau, như hai làn của một con đường. Enzyme chỉ thêm chữ mới ở đầu 3'.

Vậy hãy lấy một mạch ngắn, dài chừng hai mươi chữ, khớp với một chỗ trong hệ gene. Một mạch ngắn như thế gọi là *mồi*. Ở chỗ nó đã bắt cặp, nó chìa đầu 3' ra, và enzyme khởi đầu ở đó. Nơi nào không có mồi thì enzyme đứng không.

Một mồi nói bắt đầu ở đâu. Cho phía bên kia bạn lấy một mồi thứ hai. Nó bắt cặp với mạch *kia*, và hướng ngược về phía mồi thứ nhất. Hai mồi nhìn nhau qua đoạn mà bạn muốn có. Mỗi mồi khởi đầu một bản sao chạy xuyên qua đoạn ấy, rồi vượt quá chỗ của mồi kia. Ở mục sau bạn sẽ thấy vì sao cặp điểm đầu này cũng tạo ra hai điểm cuối.

::: example ex:f7-09-twenty-letters (Vì sao hai mươi chữ là một địa chỉ)
Một chỗ trong mạch có thể mang một trong bốn chữ. Vậy có $4^{10} = 1048576$ từ mười chữ và $4^{20} = 1.1 \times 10^{12}$ từ hai mươi chữ.

Hệ gene của một người có 3,2 tỉ chỗ để bắt đầu trên mỗi mạch trong hai mạch, tất cả là $6.4 \times 10^9$. Giả sử các chữ nối nhau một cách ngẫu nhiên. Khi đó một từ hai mươi chữ cho trước sẽ tình cờ đứng ở
$$ \frac{6.4 \times 10^9}{1.1 \times 10^{12}} = 0.0058 $$
chỗ, còn một từ mười chữ ở $6.4 \times 10^9/1048576 = 6100$ chỗ.

Mười chữ giống như một cái tên gọi trong một nước đông dân. Hai mươi chữ thì gần như luôn là một địa chỉ đầy đủ.
:::

*Đã giả định điều gì?* Rằng các chữ đến một cách ngẫu nhiên, mà trong hệ gene thì không phải thế. Có những đoạn đứng ở đó cả nghìn lần, gần giống hệt nhau. Mồi cũng bám, tuy yếu hơn, vào những chỗ chỉ khớp gần đúng. Vậy địa chỉ là tốt, nhưng nó cần một bằng chứng từ bên ngoài. Độ dài của sản phẩm, nhìn thấy trên gel, là bằng chứng thứ nhất. Trình tự của nó là bằng chứng tốt nhất.

## Phương pháp nói được gì

Thế là việc tìm kiếm đã trở thành một câu hỏi: trong mẫu có chỗ nào cả hai mồi đều khớp, cách nhau đúng khoảng và quay mặt vào nhau không? Nếu có, các bản sao hiện ra. Nếu không, chẳng có gì lớn lên.

Về phần còn lại của thư viện thì các bản sao im lặng.

::: check chk:f7-09-one-primer
Có người quên mồi thứ hai. (a) Lúc đầu ống chứa một mảnh mạch kép. Sau 30 vòng có bao nhiêu mạch mới, nếu mồi duy nhất ấy làm việc trong mỗi vòng? (b) Vì sao đây không phải là phản ứng chuỗi?
:::
